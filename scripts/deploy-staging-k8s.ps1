param(
    [Parameter(Mandatory=$true)]
    [string]$ReleaseManifest,
    [string]$RepoRoot = (Get-Location).Path,
    [string]$KubeContext = $env:STAGING_KUBE_CONTEXT,
    [string]$BaseUrl = $env:SMARTEDU_STAGING_URL,
    [int]$MigrationTimeoutSeconds = 300,
    [int]$RolloutTimeoutSeconds = 300
)

$ErrorActionPreference = "Stop"
Set-Location $RepoRoot

function Assert-NativeSuccess([string]$Step) {
    if ($LASTEXITCODE -ne 0) { throw "$Step failed (exit code $LASTEXITCODE)." }
}

if (-not $KubeContext) {
    throw "STAGING_KUBE_CONTEXT or -KubeContext is required."
}

$CurrentContext = (kubectl config current-context).Trim()
if ($CurrentContext -ne $KubeContext) {
    throw "Current kubectl context '$CurrentContext' does not match expected staging context '$KubeContext'."
}

if ($KubeContext -match "(^|[-_/])(prod|production)([-_/]|$)") {
    throw "Refusing to run staging deployment against a production-looking context: $KubeContext"
}

python .\scripts\staging-preflight.py `
    --release-manifest $ReleaseManifest
Assert-NativeSuccess "Staging preflight"

$Rendered = ".\deploy\kubernetes\rendered-staging.yaml"
$SplitDir = ".\deploy\kubernetes\rendered-staging"

python .\scripts\render-staging-release.py `
    $ReleaseManifest `
    --output $Rendered
Assert-NativeSuccess "Staging bundle rendering"

python .\scripts\verify-k8s-bundle.py $Rendered
Assert-NativeSuccess "Kubernetes bundle verification"
python .\scripts\verify-staging-bundle.py $Rendered
Assert-NativeSuccess "Staging bundle verification"

if (Test-Path $SplitDir) {
    Remove-Item -Recurse -Force $SplitDir
}
python .\scripts\split-staging-bundle.py `
    $Rendered `
    --output-dir $SplitDir
Assert-NativeSuccess "Staging bundle splitting"

Write-Host "=== Apply staging foundation ==="
kubectl --context $KubeContext apply -f "$SplitDir\01-foundation.yaml"
Assert-NativeSuccess "Staging foundation apply"

Write-Host "=== Verify staging secrets ==="
python .\scripts\staging-secret-check.py --context $KubeContext
Assert-NativeSuccess "Staging secret check"

$MigrationFile = "$SplitDir\02-migrations.yaml"
$MigrationContent = [string](Get-Content $MigrationFile -Raw)
if ($MigrationContent.Trim()) {
    Write-Host "=== Run migration jobs ==="

    kubectl --context $KubeContext `
        -n smartedu-staging `
        delete job `
        -l smartedu.io/job=migration `
        --ignore-not-found=true
    Assert-NativeSuccess "Staging migration cleanup"

    kubectl --context $KubeContext apply -f $MigrationFile
    Assert-NativeSuccess "Staging migration apply"

    $Jobs = kubectl --context $KubeContext `
        -n smartedu-staging `
        get jobs `
        -l smartedu.io/job=migration `
        -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{end}'
    Assert-NativeSuccess "Staging migration job list"

    foreach ($Job in ($Jobs -split "`n")) {
        if (-not $Job.Trim()) { continue }
        kubectl --context $KubeContext `
            -n smartedu-staging `
            wait `
            --for=condition=complete `
            "job/$($Job.Trim())" `
            "--timeout=${MigrationTimeoutSeconds}s"
        Assert-NativeSuccess "Staging migration $Job"
    }
}
else {
    Write-Host "No migration jobs in this release."
}

Write-Host "=== Deploy staging application ==="
kubectl --context $KubeContext apply -f "$SplitDir\03-application.yaml"
Assert-NativeSuccess "Staging application apply"

$Deployments = kubectl --context $KubeContext `
    -n smartedu-staging `
    get deployment `
    -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{end}'
Assert-NativeSuccess "Staging deployment list"

foreach ($Deployment in ($Deployments -split "`n")) {
    if (-not $Deployment.Trim()) { continue }
    kubectl --context $KubeContext `
        -n smartedu-staging `
        rollout status `
        "deployment/$($Deployment.Trim())" `
        "--timeout=${RolloutTimeoutSeconds}s"
    Assert-NativeSuccess "Staging rollout for $Deployment"
}

if ($BaseUrl) {
    Write-Host "=== Public smoke ==="
    python .\scripts\staging-public-smoke.py --base-url $BaseUrl
    Assert-NativeSuccess "Staging public smoke"
}
else {
    Write-Warning "SMARTEDU_STAGING_URL not set; public smoke skipped."
}

Write-Host "Staging deployment completed."

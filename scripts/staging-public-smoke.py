from __future__ import annotations

import argparse
import ssl
import time
import urllib.error
import urllib.request


def get(url: str) -> tuple[int, str]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "smartedu-staging-smoke/1.0",
            "Accept": "application/json,text/html",
        },
    )
    try:
        response = urllib.request.urlopen(
            request, timeout=8, context=ssl.create_default_context(),
        )
    except urllib.error.HTTPError as exc:
        response = exc
    with response:
        return response.status, response.read(512).decode(errors="replace")


def wait(url: str, expected: int, timeout: int) -> tuple[bool, str]:
    deadline = time.monotonic() + timeout
    last = ""
    while time.monotonic() < deadline:
        try:
            status, body = get(url)
            last = f"{status} {body[:120]}"
            if status == expected:
                return True, last
        except Exception as exc:
            last = str(exc)
        time.sleep(2)
    return False, last


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument(
        "--gateway-health-path",
        default="/api/health",
        help=(
            "Public Gateway health/smoke path after Ingress routing. "
            "Reconcile this with the merged Gateway contract."
        ),
    )
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args()

    base = args.base_url.rstrip("/")
    gateway_path = "/" + args.gateway_health_path.lstrip("/")
    checks = [
        ("frontend", base + "/", 200),
        ("gateway-health", base + gateway_path, 200),
        ("finance-route", base + "/api/v1/finance/reports/summary", 401),
        ("payroll-route", base + "/api/v1/payroll/reports/summary", 401),
    ]
    failures = []
    for name, url, expected in checks:
        ok, detail = wait(url, expected, args.timeout)
        print(("PASS" if ok else "FAIL"), name, detail)
        if not ok:
            failures.append(name)

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

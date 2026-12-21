import { useState, type FormEvent } from "react";
import { Link, Navigate } from "react-router-dom";
import { Compass, Eye, EyeOff } from "lucide-react";
import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { UniversityBrand } from "../components/ui/UniversityBrand";
import { useAuth } from "../features/auth/useAuth";
import { primaryRole } from "../features/auth/permissions";
import { ApiError } from "../lib/api-client";

export function LoginPage({ role }: { role?: "student" | "teacher" } = {}) {
  const { state, user, login } = useAuth();
  const [error, setError] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [submitting, setSubmitting] = useState(false);

  if (state === "authenticated" && user) {
    const destination = primaryRole(user.roles);
    return <Navigate to={destination ? "/app/" + destination : "/app"} replace />;
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setError("");
    setSubmitting(true);
    try {
      await login({ email: String(form.get("email") ?? "").trim(), password: String(form.get("password") ?? "") }, role);
    } catch (reason) {
      setError(reason instanceof ApiError && reason.status === 401
        ? "Invalid email or password"
        : reason instanceof Error ? reason.message : "Sign in failed. Try again.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <main className="auth-layout">
      <aside className="auth-story">
        <UniversityBrand subtitle="Academic portal" />
      </aside>
      <div className="auth-form-area">
        <section>
          <h1 className="text-2xl font-bold">{role === "teacher" ? "Faculty sign in" : role === "student" ? "Student sign in" : "Sign in"}</h1>
          {role === "teacher" && <p className="mt-2 text-sm text-muted">Authorized personnel only. Accounts are provisioned by administration.</p>}
          <form className="mt-6 space-y-4" onSubmit={(event) => void submit(event)} noValidate>
            <Input label="Email" name="email" type="email" autoComplete="username" />
            <div className="relative">
              <Input label="Password" name="password" type={showPassword ? "text" : "password"} autoComplete="current-password" className="pr-12" />
              <button type="button" aria-label={showPassword ? "Hide password" : "Show password"} onClick={() => setShowPassword(!showPassword)}
                className="absolute right-1 top-[30px] inline-flex h-11 w-11 items-center justify-center rounded-lg text-muted hover:text-ink">
                {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
              </button>
            </div>
            {error && <p className="rounded-xl border border-danger/40 bg-danger-soft px-3 py-2 text-sm text-danger-ink" role="alert">{error}</p>}
            <Button type="submit" className="w-full" disabled={submitting || state === "booting"}>{submitting ? "Signing in…" : "Sign in"}</Button>
          </form>
          <nav aria-label="Sign-in help" className="mt-4 flex flex-wrap justify-between gap-x-4 text-sm font-semibold text-primary-ink">
            <Link className="inline-flex min-h-11 items-center hover:underline" to="/forgot-password">Forgot password?</Link>
            {role !== "teacher" && <Link className="inline-flex min-h-11 items-center hover:underline" to="/register">Create a student account</Link>}
            <Link className="inline-flex min-h-11 items-center gap-2 hover:underline" to="/explore"><Compass size={16} /> Campus Explorer</Link>
          </nav>
        </section>
      </div>
    </main>
  );
}

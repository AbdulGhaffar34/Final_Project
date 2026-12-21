import { UniversityBrand } from "../components/ui/UniversityBrand";
import { zodResolver } from "@hookform/resolvers/zod";
import { useState } from "react";
import { useForm } from "react-hook-form";
import { Link, Navigate, useNavigate } from "react-router-dom";
import { z } from "zod";
import { Check, X as XIcon, Eye, EyeOff } from "lucide-react";

import { Button } from "../components/ui/Button";
import { Input } from "../components/ui/Input";
import { useAuth } from "../features/auth/useAuth";
import { ApiError } from "../lib/api-client";
import { campuses, isCampusName, type CampusName } from "../features/campuses/catalog";

const strongPassword = z
  .string()
  .min(12, "Use at least 12 characters.")
  .max(128, "Use at most 128 characters.")
  .regex(/[a-z]/, "Add a lowercase letter.")
  .regex(/[A-Z]/, "Add an uppercase letter.")
  .regex(/[0-9]/, "Add a number.")
  .regex(/[^A-Za-z0-9]/, "Add a symbol.");

const schema = z
  .object({
    full_name: z.string().trim().min(2, "Enter your full name.").max(160),
    email: z.string().trim().email("Enter a valid email address."),
    password: strongPassword,
    campus: z.custom<CampusName>((value) => typeof value === "string" && isCampusName(value), "Choose your campus."),
    confirmPassword: z.string()
  })
  .refine((values) => values.password === values.confirmPassword, {
    path: ["confirmPassword"],
    message: "Passwords do not match."
  });

type FormValues = z.infer<typeof schema>;

export function RegisterPage() {
  const navigate = useNavigate();
  const { registerStudent, state } = useAuth();
  const [serverError, setServerError] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirm, setShowConfirm] = useState(false);

  const {
    register,
    handleSubmit,
    watch,
    formState: { errors, isSubmitting }
  } = useForm<FormValues>({ resolver: zodResolver(schema), mode: "onChange" });

  if (state === "authenticated") return <Navigate to="/app" replace />;

  const watchedPassword = watch("password") || "";

  const criteria = [
    { label: "At least 12 characters", met: watchedPassword.length >= 12 },
    { label: "One uppercase letter (A-Z)", met: /[A-Z]/.test(watchedPassword) },
    { label: "One lowercase letter (a-z)", met: /[a-z]/.test(watchedPassword) },
    { label: "One number (0-9)", met: /[0-9]/.test(watchedPassword) },
    { label: "One special symbol (!@#$...)", met: /[^A-Za-z0-9]/.test(watchedPassword) },
  ];

  const onSubmit = handleSubmit(async (input) => {
    const { full_name, email, password, campus } = input;
    setServerError("");
    try {
      const { emailVerificationRequired } = await registerStudent({ full_name, email, password, campus });
      navigate(emailVerificationRequired
        ? "/verify-email/request?email=" + encodeURIComponent(email)
        : "/app/student", { replace: true });
    } catch (error) {
      const details = error instanceof ApiError
        ? (error.body as { detail?: { reasons?: string[] } } | undefined)?.detail
        : undefined;
      setServerError(details?.reasons?.join(". ") || (error instanceof Error ? error.message : "Registration failed."));
    }
  });

  return (
    <main className="subtle-grid relative flex min-h-dvh items-center justify-center px-4 py-10">
      <section className="panel w-full max-w-md p-7 sm:p-8 shadow-md">
        <div className="flex items-center gap-2 mb-4 text-primary-ink">
          <UniversityBrand subtitle="Create your account" />
        </div>

        <h1 className="text-2xl font-bold">Create student account</h1>
        <p className="mt-2 text-sm leading-6 text-muted">
          Public registration creates a Student account. Teacher and Admin accounts
          are provisioned by university administrators.
        </p>

        <form className="mt-7 space-y-4" onSubmit={onSubmit} noValidate>
          <Input
            label="Full name"
            autoComplete="name"
            error={errors.full_name?.message}
            {...register("full_name")}
          />
          <Input
            label="Email"
            type="email"
            autoComplete="email"
            error={errors.email?.message}
            {...register("email")}
          />

          <div>
            <label htmlFor="registration-campus" className="mb-1.5 block text-sm font-medium">Campus</label>
            <select id="registration-campus" className="min-h-11 w-full rounded-xl border border-line bg-panel px-3 text-ink"
              defaultValue="" aria-invalid={!!errors.campus} aria-describedby={errors.campus ? "registration-campus-error" : undefined}
              {...register("campus")}>
              <option value="" disabled>Select your campus</option>
              {campuses.map(({ code, name }) => <option key={code} value={name}>{name}</option>)}
            </select>
            {errors.campus && <p id="registration-campus-error" className="mt-1 text-sm text-danger-ink">{errors.campus.message}</p>}
          </div>

          <div className="relative">
            <Input
              label="Password"
              type={showPassword ? "text" : "password"}
              autoComplete="new-password"
              className="pr-12"
              error={errors.password?.message}
              {...register("password")}
            />
            <button
              type="button"
              aria-label={showPassword ? "Hide password" : "Show password"}
              onClick={() => setShowPassword(!showPassword)}
              className="absolute right-1 top-[30px] inline-flex h-11 w-11 items-center justify-center rounded-lg text-muted hover:text-ink transition"
            >
              {showPassword ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </div>

          {/* Interactive Criteria Checklist */}
          {watchedPassword.length > 0 && (
            <div className="rounded-xl border border-line bg-surface/50 p-3 space-y-1.5 text-xs">
              <span className="font-semibold text-muted block mb-1">Password Requirements:</span>
              {criteria.map((c, i) => (
                <div
                  key={i}
                  className={`flex items-center gap-2 transition ${
                    c.met ? "text-success-ink font-medium" : "text-muted"
                  }`}
                >
                  {c.met ? (
                    <Check size={14} className="text-success-ink shrink-0" />
                  ) : (
                    <XIcon size={14} className="text-muted/60 shrink-0" />
                  )}
                  <span>{c.label}</span>
                </div>
              ))}
            </div>
          )}

          <div className="relative">
            <Input
              label="Confirm password"
              type={showConfirm ? "text" : "password"}
              autoComplete="new-password"
              className="pr-12"
              error={errors.confirmPassword?.message}
              {...register("confirmPassword")}
            />
            <button
              type="button"
              aria-label={showConfirm ? "Hide confirm password" : "Show confirm password"}
              onClick={() => setShowConfirm(!showConfirm)}
              className="absolute right-1 top-[30px] inline-flex h-11 w-11 items-center justify-center rounded-lg text-muted hover:text-ink transition"
            >
              {showConfirm ? <EyeOff size={18} /> : <Eye size={18} />}
            </button>
          </div>

          {serverError ? (
            <div
              className="rounded-xl border border-danger/40 bg-danger-soft px-3 py-2 text-sm text-danger-ink"
              role="alert"
            >
              {serverError}
            </div>
          ) : null}

          <Button type="submit" className="w-full" disabled={isSubmitting || state === "booting"}>
            {isSubmitting ? "Creating account…" : "Register"}
          </Button>
        </form>

        <p className="mt-6 text-center text-sm text-muted">
          Already have an account?{" "}
          <Link className="inline-flex min-h-11 items-center px-1 font-semibold text-primary-ink hover:underline" to="/login">
            Sign in
          </Link>
        </p>
      </section>
    </main>
  );
}

import { createContext, useContext } from "react";
import type { AppRole, AuthUser, LoginInput, RegisterInput } from "./types";

export type AuthState = "booting" | "authenticated" | "anonymous";

export type AuthContextValue = {
  state: AuthState;
  user: AuthUser | null;
  login: (input: LoginInput, requiredRole?: AppRole) => Promise<void>;
  registerStudent: (input: RegisterInput) => Promise<{ emailVerificationRequired: boolean }>;
  logout: () => Promise<void>;
  reloadUser: () => Promise<void>;
};

export const AuthContext = createContext<AuthContextValue | null>(null);

export function useAuth() {
  const value = useContext(AuthContext);
  if (!value) throw new Error("useAuth must be used inside AuthProvider.");
  return value;
}

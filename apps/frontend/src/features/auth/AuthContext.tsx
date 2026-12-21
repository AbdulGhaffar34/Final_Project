import {
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
  type PropsWithChildren
} from "react";

import { useQueryClient } from "@tanstack/react-query";
import { AuthContext, type AuthState } from "./useAuth";
import { refreshAccessToken } from "../../lib/api-client";
import { tokenStore } from "../../lib/token-store";
import {
  getCurrentUser,
  login as loginRequest,
  logout as logoutRequest,
  register as registerRequest
} from "./auth-api";
import { hasAnyRole } from "./permissions";
import type { AppRole, AuthUser, LoginInput, RegisterInput } from "./types";

const IDLE_TIMEOUT_MS = 10 * 60 * 1000;

export function AuthProvider({ children }: PropsWithChildren) {
  const queryClient = useQueryClient();
  const [state, setState] = useState<AuthState>("booting");
  const [user, setUser] = useState<AuthUser | null>(null);
  const sessionChannel = useRef<BroadcastChannel | null>(null);

  const clearSession = useCallback(() => {
    tokenStore.clear();
    void queryClient.cancelQueries();
    queryClient.clear();
    setUser(null);
    setState("anonymous");
  }, [queryClient]);

  const reloadUser = useCallback(async () => {
    const revision = tokenStore.getRevision();
    try {
      const currentUser = await getCurrentUser();
      if (tokenStore.getRevision() !== revision) return;
      setUser(currentUser);
      setState("authenticated");
    } catch (error) {
      if (tokenStore.getRevision() === revision) clearSession();
      throw error;
    }
  }, [clearSession]);

  useEffect(() => {
    let cancelled = false;

    const bootstrap = async () => {
      if (!tokenStore.getAccessToken()) {
        const refreshed = await refreshAccessToken();
        if (!refreshed) {
          if (!cancelled) setState("anonymous");
          return;
        }
      }
      if (!cancelled) await reloadUser();
    };

    void bootstrap().catch(() => { if (!cancelled) clearSession(); });
    return () => {
      cancelled = true;
    };
  }, [reloadUser, clearSession]);

  const login = useCallback(
    async (input: LoginInput, requiredRole?: AppRole) => {
      clearSession();
      const revision = tokenStore.getRevision();
      const tokens = await loginRequest(input);
      if (tokenStore.getRevision() !== revision) return;
      tokenStore.setAccessToken(tokens.accessToken);
      let currentUser: AuthUser;
      try {
        currentUser = await getCurrentUser();
      } catch (error) {
        if (tokenStore.getRevision() === revision) clearSession();
        throw error;
      }
      if (tokenStore.getRevision() !== revision) return;
      if (requiredRole && !hasAnyRole(currentUser.roles, [requiredRole])) {
        try {
          await logoutRequest();
        } catch {
          // ignore
        }
        clearSession();
        throw new Error(
          requiredRole === "teacher"
            ? "Access denied: Only valid Faculty credentials can sign in here."
            : requiredRole === "student"
            ? "Access denied: Only valid Student credentials can sign in here."
            : "Access denied: Insufficient permissions for this portal."
        );
      }
      setUser(currentUser);
      setState("authenticated");
    },
    [clearSession]
  );

  const registerStudent = useCallback(async (input: RegisterInput) => {
    clearSession();
    const revision = tokenStore.getRevision();
    const result = await registerRequest(input);
    if (tokenStore.getRevision() !== revision || result.emailVerificationRequired) return result;
    if (!result.accessToken) throw new Error("Registration did not establish a session.");
    tokenStore.setAccessToken(result.accessToken);
    await reloadUser();
    return result;
  }, [clearSession, reloadUser]);

  useEffect(() => tokenStore.onClear(clearSession), [clearSession]);

  useEffect(() => {
    if (typeof BroadcastChannel === "undefined") return;
    const channel = new BroadcastChannel("iub-session");
    channel.onmessage = (event: MessageEvent) => {
      if (event.data === "signed-out") clearSession();
    };
    sessionChannel.current = channel;
    return () => {
      sessionChannel.current = null;
      channel.close();
    };
  }, [clearSession]);

  useEffect(() => {
    const restore = (event: PageTransitionEvent) => {
      if (event.persisted && state === "authenticated") {
        setUser(null);
        setState("booting");
        void reloadUser().catch(() => undefined);
      }
    };
    window.addEventListener("pageshow", restore);
    return () => window.removeEventListener("pageshow", restore);
  }, [reloadUser, state]);

  const logout = useCallback(async () => {
    const request = logoutRequest();
    clearSession();
    sessionChannel.current?.postMessage("signed-out");
    await request;
  }, [clearSession]);

  useEffect(() => {
    if (state !== "authenticated") return;

    let timer = window.setTimeout(() => {
      void logout().catch(() => undefined);
    }, IDLE_TIMEOUT_MS);

    const reset = () => {
      window.clearTimeout(timer);
      timer = window.setTimeout(() => {
        void logout().catch(() => undefined);
      }, IDLE_TIMEOUT_MS);
    };

    const events: Array<keyof WindowEventMap> = [
      "pointerdown",
      "keydown",
      "scroll",
      "touchstart"
    ];
    events.forEach((event) =>
      window.addEventListener(event, reset, { passive: true })
    );

    return () => {
      window.clearTimeout(timer);
      events.forEach((event) => window.removeEventListener(event, reset));
    };
  }, [state, logout]);

  const value = useMemo(
    () => ({ state, user, login, registerStudent, logout, reloadUser }),
    [state, user, login, registerStudent, logout, reloadUser]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}


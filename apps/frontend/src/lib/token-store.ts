let accessToken: string | null = null;
let revision = 0;
const clearListeners = new Set<() => void>();

/**
 * Sprint 18 deliberately keeps the access token in process memory only.
 *
 * The refresh token is owned by Identity and stored in a Secure, HttpOnly,
 * SameSite=Lax cookie scoped to /api/v1/identity/auth. Browser JavaScript
 * cannot read it.
 */
export const tokenStore = {
  getRevision: () => revision,
  getAccessToken: () => accessToken,

  setAccessToken(value: string) {
    accessToken = value;
  },

  // Compatibility shim for older call sites. The refresh token argument is
  // intentionally ignored and never written to Web Storage.
  setTokens(value: string, _refreshToken?: string | null) {
    void _refreshToken;
    accessToken = value;
  },

  // Refresh tokens are no longer JavaScript-readable.
  getRefreshToken: () => null,

  onClear(listener: () => void) {
    clearListeners.add(listener);
    return () => { clearListeners.delete(listener); };
  },

  clear() {
    revision += 1;
    const hadToken = accessToken !== null;
    accessToken = null;
    // Notify once; listeners may themselves clear an already empty session.
    if (hadToken) clearListeners.forEach((listener) => listener());
  }
};

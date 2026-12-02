// The signed-in account: who it is, signing in and out, and the account API.
import { requestJson } from "./challenges/problems.js";

// The URL that signs in with Google and comes back to `hash` (a route such
// as "#/problems/sum-to-n"). The server only accepts routes of this app.
export function loginUrl(hash = "#/problems") {
    const route = hash.startsWith("#/") ? hash : "#/problems";
    return `/auth/login?next=${encodeURIComponent(`/${route}`)}`;
}

// What a failed sign-in shows, by the code the server sent back. The page
// never shows text from the link itself, so a crafted link cannot put words
// on it; the server logs the actual reason for developers.
const LOGIN_ERRORS = {
    unavailable: "Google sign-in is unavailable right now.",
    cancelled: "Sign-in was cancelled.",
    expired: "Sign-in expired before it finished. Sign in again.",
};

// The message for a failed sign-in named in the route's query, or null.
export function loginErrorFrom(hash) {
    const query = hash.split("?")[1];
    if (!query) return null;
    const code = new URLSearchParams(query).get("login_error");
    if (code === null) return null;
    return LOGIN_ERRORS[code] ?? LOGIN_ERRORS.unavailable;
}

export async function fetchMe(signal) {
    return requestJson("/api/me", { signal });
}

export async function logout() {
    await fetch("/auth/logout", { method: "POST", headers: { "Content-type": "application/json" } });
}

export const accountApi = {
    submit: (slug, code) => requestJson(`/problems/${encodeURIComponent(slug)}/submit`, { body: { code } }),
    submission: (id, signal) => requestJson(`/api/submissions/${encodeURIComponent(id)}`, { signal }),
    history: (slug, signal) => requestJson(`/api/problems/${encodeURIComponent(slug)}/submissions`, { signal }),
    progress: (signal) => requestJson("/api/progress", { signal }),
    profile: (timeZone, signal) => requestJson(`/api/profile?tz=${encodeURIComponent(timeZone)}`, { signal }),
    draft: (slug, signal) => requestJson(`/api/drafts/${encodeURIComponent(slug)}`, { signal }),
    saveDraft: (slug, code) => requestJson(`/api/drafts/${encodeURIComponent(slug)}`, { body: { code }, method: "PUT" }),
    importLocal: (payload) => requestJson("/api/import", { body: payload }),
};

// All calls to the back end are made from this file.
const KEY = "school_tokens";

export function getTokens() {
  try {
    return JSON.parse(sessionStorage.getItem(KEY));
  } catch {
    return null;
  }
}

export function saveTokens(tokens) {
  if (tokens) sessionStorage.setItem(KEY, JSON.stringify(tokens));
  else sessionStorage.removeItem(KEY);
}

function errorMessage(body, status) {
  const detail = body?.detail;
  if (typeof detail === "string") return detail;
  if (Array.isArray(detail)) {
    // validation errors from FastAPI
    return detail.map((e) => `${e.loc.slice(1).join(".")}: ${e.msg}`).join("; ");
  }
  if (status >= 500) return "Server error. Check that the back end is running.";
  return `Request failed (${status})`;
}

function send(path, { method = "GET", json, form } = {}) {
  const headers = {};
  const tokens = getTokens();
  if (tokens) headers.Authorization = `Bearer ${tokens.access_token}`;
  let body;
  if (json !== undefined) {
    headers["Content-Type"] = "application/json";
    body = JSON.stringify(json);
  }
  if (form) body = new URLSearchParams(form);
  return fetch(`/api${path}`, { method, headers, body });
}

// A refresh token works only once, so all waiting requests share one refresh
let refreshing = null;

function refreshTokens() {
  refreshing ??= fetch("/api/auth/refresh", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh_token: getTokens()?.refresh_token ?? "" }),
  })
    .then(async (res) => {
      if (!res.ok) return false;
      saveTokens(await res.json());
      return true;
    })
    .catch(() => false)
    .finally(() => (refreshing = null));
  return refreshing;
}

export async function api(path, options) {
  let res;
  try {
    res = await send(path, options);
    if (res.status === 401 && getTokens() && path !== "/auth/login") {
      if (await refreshTokens()) {
        res = await send(path, options);
      } else {
        saveTokens(null);
        window.location.assign("/login");
      }
    }
  } catch {
    throw new Error("Cannot reach the server. Is the back end running?");
  }
  const text = await res.text();
  let body = null;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    // the reply was not JSON
  }
  if (!res.ok) {
    const error = new Error(errorMessage(body, res.status));
    error.status = res.status;
    throw error;
  }
  return body;
}

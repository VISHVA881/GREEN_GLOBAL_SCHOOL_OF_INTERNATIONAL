import { createContext, useContext, useState } from "react";
import { api, getTokens, saveTokens } from "./api";

const AuthContext = createContext(null);

// The role is stored inside the access token. The back end checks it again.
function readUser() {
  const tokens = getTokens();
  if (!tokens) return null;
  try {
    const part = tokens.access_token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    const data = JSON.parse(atob(part));
    return { id: Number(data.sub), role: data.role };
  } catch {
    return null;
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(readUser);

  async function login(username, password) {
    saveTokens(null);
    const tokens = await api("/auth/login", { method: "POST", form: { username, password } });
    saveTokens(tokens);
    setUser(readUser());
  }

  async function logout() {
    const refresh_token = getTokens()?.refresh_token;
    try {
      await api("/auth/logout", { method: "POST", json: { refresh_token } });
    } catch {
      // log out in the browser even if the server cannot be reached
    }
    saveTokens(null);
    setUser(null);
  }

  return <AuthContext.Provider value={{ user, login, logout }}>{children}</AuthContext.Provider>;
}

export const useAuth = () => useContext(AuthContext);

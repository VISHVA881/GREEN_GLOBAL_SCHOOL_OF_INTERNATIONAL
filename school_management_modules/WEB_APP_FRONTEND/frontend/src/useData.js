import { useCallback, useEffect, useState } from "react";
import { api } from "./api";
import { useAuth } from "./auth";
import { SOURCES, canSee } from "./config/resources";

// Load data from one URL. Pass null to load nothing.
export function useFetch(path) {
  const [state, setState] = useState({ path: null, data: null, error: "" });
  const [version, setVersion] = useState(0);

  useEffect(() => {
    if (!path) return;
    let current = true; // ignore replies that arrive after the page changed
    api(path)
      .then((data) => current && setState({ path, data, error: "" }))
      .catch((e) => current && setState({ path, data: null, error: e.message }));
    return () => {
      current = false;
    };
  }, [path, version]);

  const reload = useCallback(() => setVersion((v) => v + 1), []);
  const ready = state.path === path;
  return {
    data: ready ? state.data : null,
    error: ready ? state.error : "",
    loading: Boolean(path) && !ready,
    reload,
  };
}

// Load drop-down lists, for example useOptions(["students", "classes"])
export function useOptions(names) {
  const { user } = useAuth();
  const key = names.join(",");
  const [lists, setLists] = useState({});

  useEffect(() => {
    let current = true;
    const wanted = new Set();
    const add = (name) => {
      wanted.add(name);
      SOURCES[name].uses?.forEach(add);
    };
    key.split(",").filter(Boolean).forEach(add);

    Promise.all(
      [...wanted].map((name) =>
        canSee(name, user.role)
          ? api(`${SOURCES[name].path}?limit=500`)
              .then((rows) => [name, rows])
              .catch(() => [name, null])
          : [name, null]
      )
    ).then((entries) => current && setLists(Object.fromEntries(entries)));
    return () => {
      current = false;
    };
  }, [key, user.role]);

  // Readable name for an ID, for example label("students", 3)
  function label(source, id) {
    if (id === null || id === undefined) return "";
    const row = lists[source]?.find((r) => r.id === id);
    return row ? SOURCES[source].label(row, label) : `#${id}`;
  }

  // undefined = still loading, null = this role cannot see the list
  const options = (source) =>
    lists[source] &&
    lists[source].map((row) => ({ value: row.id, label: SOURCES[source].label(row, label) }));

  return { label, options };
}

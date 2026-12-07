import { useState } from "react";
import { api } from "../api";
import { useAuth } from "../auth";
import FormModal from "../components/FormModal";
import { Badge, Message, Table } from "../components/ui";
import { canSee, canWrite } from "../config/resources";
import { useFetch, useOptions } from "../useData";

const PAGE_SIZE = 10;

// One page that handles list, add, edit and delete for any table
export default function ResourcePage({ resource }) {
  const { user } = useAuth();
  const { data, error, loading, reload } = useFetch(`${resource.path}?limit=500`);
  const fields = resource.fields.filter((f) => !f.formRoles || f.formRoles.includes(user.role));
  const { label, options } = useOptions(
    resource.fields.filter((f) => f.type === "ref").map((f) => f.source)
  );
  const [editing, setEditing] = useState(undefined); // undefined = closed, null = new
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(0);
  const [notice, setNotice] = useState({});

  const writable = canWrite(resource, user.role);
  const deletable = user.role === "admin";

  function text(field, row) {
    const value = row[field.name];
    if (value === null || value === undefined || value === "") return "—";
    if (field.type === "ref") return label(field.source, value);
    if (field.type === "checkbox") return value ? "Yes" : "No";
    if (field.type === "time") return value.slice(0, 5);
    return String(value);
  }

  const columns = resource.fields
    .filter((f) => !f.hideInTable && !(f.type === "ref" && !canSee(f.source, user.role)))
    .map((f) => ({
      key: f.name,
      label: f.label,
      render: (row) =>
        f.name === "status" && row.status ? <Badge value={row.status} /> : text(f, row),
    }));

  const rows = data?.filter((row) =>
    resource.fields.some((f) => text(f, row).toLowerCase().includes(search.toLowerCase()))
  );
  const pages = Math.max(1, Math.ceil((rows?.length ?? 0) / PAGE_SIZE));
  const current = Math.min(page, pages - 1);

  async function save(values) {
    if (editing) await api(`${resource.path}/${editing.id}`, { method: "PATCH", json: values });
    else await api(resource.path, { method: "POST", json: values });
    setEditing(undefined);
    setNotice({ success: "Saved" });
    reload();
  }

  async function remove(row) {
    if (!window.confirm("Delete this record? This cannot be undone.")) return;
    try {
      await api(`${resource.path}/${row.id}`, { method: "DELETE" });
      setNotice({ success: "Deleted" });
      reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  async function runAction() {
    try {
      const result = await api(resource.action.path, { method: "POST" });
      setNotice({ success: `${result.updated} record(s) updated` });
      reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  return (
    <section>
      <header className="page-head">
        <h1>{resource.title}</h1>
        <div className="buttons">
          {writable && resource.action && (
            <button className="secondary" onClick={runAction}>{resource.action.label}</button>
          )}
          {writable && <button onClick={() => setEditing(null)}>Add new</button>}
        </div>
      </header>

      <input
        className="search"
        type="search"
        placeholder="Search…"
        aria-label="Search"
        value={search}
        onChange={(e) => {
          setSearch(e.target.value);
          setPage(0);
        }}
      />
      <Message {...notice} />
      <Message error={error} loading={loading} />

      <Table
        columns={columns}
        rows={rows?.slice(current * PAGE_SIZE, (current + 1) * PAGE_SIZE)}
        actions={
          writable || deletable
            ? (row) => (
                <>
                  {writable && <button className="link" onClick={() => setEditing(row)}>Edit</button>}
                  {deletable && <button className="link danger" onClick={() => remove(row)}>Delete</button>}
                </>
              )
            : null
        }
      />

      {pages > 1 && (
        <div className="pager">
          <button className="secondary" disabled={current === 0} onClick={() => setPage(current - 1)}>Previous</button>
          <span>Page {current + 1} of {pages}</span>
          <button className="secondary" disabled={current === pages - 1} onClick={() => setPage(current + 1)}>Next</button>
        </div>
      )}

      {editing !== undefined && (
        <FormModal
          title={`${editing ? "Edit" : "Add"}: ${resource.title}`}
          fields={fields}
          item={editing}
          options={options}
          onSave={save}
          onClose={() => setEditing(undefined)}
        />
      )}
    </section>
  );
}

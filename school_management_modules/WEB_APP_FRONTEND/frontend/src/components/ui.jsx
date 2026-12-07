export function Message({ error, success, loading }) {
  if (error) return <p className="msg error" role="alert">{error}</p>;
  if (success) return <p className="msg success" role="status">{success}</p>;
  if (loading) return <p className="msg">Loading…</p>;
  return null;
}

export function Badge({ value }) {
  return <span className={`badge ${value}`}>{String(value).replace("_", " ")}</span>;
}

// columns: [{ key, label, render }]
export function Table({ columns, rows, actions, empty = "No records yet" }) {
  if (!rows) return null;
  if (rows.length === 0) return <p className="msg">{empty}</p>;
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            {columns.map((c) => <th key={c.key}>{c.label}</th>)}
            {actions && <th>Actions</th>}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, i) => (
            <tr key={row.id ?? i}>
              {columns.map((c) => (
                <td key={c.key}>{c.render ? c.render(row) : row[c.key] ?? "—"}</td>
              ))}
              {actions && <td className="actions">{actions(row)}</td>}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

// A labelled drop-down used by the special pages
export function Select({ label, value, onChange, options, placeholder = "Select…" }) {
  return (
    <label className="field">
      <span>{label}</span>
      <select value={value} onChange={(e) => onChange(e.target.value)}>
        <option value="">{placeholder}</option>
        {options?.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
      </select>
    </label>
  );
}

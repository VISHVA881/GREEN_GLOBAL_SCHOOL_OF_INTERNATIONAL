import { useState } from "react";
import { Message } from "./ui";

// Value shown in the input for an existing or new record
function startValue(field, item) {
  const value = item?.[field.name];
  if (field.type === "checkbox") return value ?? false;
  if (value === null || value === undefined) return "";
  if (field.type === "time") return value.slice(0, 5);
  return String(value);
}

// Convert the text in the input into what the API expects
function convert(field, value) {
  if (field.type === "checkbox") return value;
  if (value === "") return null;
  if (field.type === "number" || field.type === "ref") return Number(value);
  return value;
}

function Input({ field, value, onChange, options, required }) {
  const common = {
    id: field.name,
    name: field.name,
    required,
    value,
    onChange: (e) => onChange(e.target.value),
  };

  if (field.type === "checkbox") {
    return <input type="checkbox" id={field.name} checked={value} onChange={(e) => onChange(e.target.checked)} />;
  }
  if (field.type === "ref" && options === undefined) {
    return (
      <select id={field.name} disabled>
        <option>Loading…</option>
      </select>
    );
  }
  if (field.type === "textarea") return <textarea rows="3" {...common} />;
  if (field.type === "select" || (field.type === "ref" && options)) {
    const list = options ?? field.options.map((o) => ({ value: o, label: o.replace("_", " ") }));
    return (
      <select {...common}>
        <option value="">Select…</option>
        {list.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
      </select>
    );
  }
  const type = { decimal: "number", ref: "number" }[field.type] ?? field.type;
  return (
    <input
      {...common}
      type={type}
      step={field.type === "decimal" ? "0.01" : undefined}
      placeholder={field.type === "ref" ? "Enter ID" : field.placeholder}
      pattern={field.pattern}
      autoComplete={field.type === "password" ? "new-password" : "off"}
    />
  );
}

export default function FormModal({ title, fields, item, options, onSave, onClose }) {
  const editing = Boolean(item);
  // Some columns cannot be changed after the record is created
  const shown = fields.filter(
    (f) => !f.readOnly && !(editing && f.fixed) && !(!editing && f.editOnly)
  );
  const [values, setValues] = useState(() =>
    Object.fromEntries(shown.map((f) => [f.name, startValue(f, item)]))
  );
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  async function submit(event) {
    event.preventDefault();
    const data = {};
    for (const field of shown) {
      const value = values[field.name];
      if (editing) {
        // send only what changed
        if (value !== startValue(field, item)) data[field.name] = convert(field, value);
      } else if (value !== "") {
        data[field.name] = convert(field, value);
      }
    }
    setSaving(true);
    setError("");
    try {
      await onSave(data);
    } catch (e) {
      setError(e.message);
      setSaving(false);
    }
  }

  return (
    <div className="overlay">
      <form className="modal" onSubmit={submit}>
        <h2>{title}</h2>
        <div className="form-grid">
          {shown.map((field) => {
            const required = field.required && !(editing && field.type === "password");
            return (
              <label key={field.name} className={`field ${field.type}`}>
                <span>
                  {field.label}
                  {required && " *"}
                </span>
                <Input
                  field={field}
                  required={required}
                  value={values[field.name]}
                  options={field.type === "ref" ? options(field.source) : null}
                  onChange={(v) => setValues((old) => ({ ...old, [field.name]: v }))}
                />
                {field.help && <small>{field.help}</small>}
              </label>
            );
          })}
        </div>
        <Message error={error} />
        <div className="buttons">
          <button type="button" className="secondary" onClick={onClose}>Cancel</button>
          <button type="submit" disabled={saving}>{saving ? "Saving…" : "Save"}</button>
        </div>
      </form>
    </div>
  );
}

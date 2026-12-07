import { useState } from "react";
import { api } from "../api";
import { Badge, Message, Select, Table } from "../components/ui";
import { useFetch, useOptions } from "../useData";

export function Inbox() {
  const { data, error, loading, reload } = useFetch("/notification/notifications/me");
  const [failure, setFailure] = useState("");

  async function read(id) {
    try {
      await api(`/notification/notifications/${id}/read`, { method: "PATCH" });
      reload();
    } catch (e) {
      setFailure(e.message);
    }
  }

  return (
    <section>
      <h1>My notifications</h1>
      <Message error={error || failure} loading={loading} />
      {data?.length === 0 && <p className="msg">You have no notifications</p>}
      {data?.map((n) => (
        <article key={n.id} className={`card note ${n.read_at ? "" : "unread"}`}>
          <h3>{n.title}</h3>
          <p>{n.message}</p>
          <small>{n.sent_at && new Date(n.sent_at).toLocaleString()}</small>
          {!n.read_at && <button className="link" onClick={() => read(n.id)}>Mark as read</button>}
        </article>
      ))}
    </section>
  );
}

const EMPTY = { template_id: "", title: "", message: "", channel: "in_app", user_ids: [] };

export function SendNotification() {
  const history = useFetch("/notification/notifications?limit=500");
  const users = useFetch("/auth/users?limit=500");
  const templates = useFetch("/notification/notification-templates?limit=500");
  const { options } = useOptions(["templates"]);
  const [form, setForm] = useState(EMPTY);
  const [notice, setNotice] = useState({});

  const set = (key, value) => setForm((old) => ({ ...old, [key]: value }));

  // Choosing a template fills in the message
  function applyTemplate(id) {
    const t = templates.data?.find((x) => x.id === Number(id));
    setForm((old) => ({
      ...old,
      template_id: id,
      ...(t && { title: t.subject || t.name, message: t.body, channel: t.channel }),
    }));
  }

  async function submit(event) {
    event.preventDefault();
    if (form.user_ids.length === 0) return setNotice({ error: "Select at least one user" });
    if (form.user_ids.length > 200) return setNotice({ error: "Select 200 users or fewer" });
    try {
      await api("/notification/notifications", {
        method: "POST",
        json: { ...form, template_id: form.template_id ? Number(form.template_id) : null },
      });
      setNotice({
        success: form.channel === "in_app" ? "Notification sent" : "Saved as pending (no email or SMS provider yet)",
      });
      setForm(EMPTY);
      history.reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  async function remove(row) {
    if (!window.confirm("Delete this notification?")) return;
    try {
      await api(`/notification/notifications/${row.id}`, { method: "DELETE" });
      history.reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  const everyone = users.data?.length > 0 && form.user_ids.length === users.data.length;

  return (
    <section>
      <h1>Send notification</h1>
      <form className="card" onSubmit={submit}>
        <div className="form-grid">
          <Select label="Template (optional)" value={form.template_id} onChange={applyTemplate} options={options("templates")} placeholder="None" />
          <Select
            label="Channel *"
            value={form.channel}
            onChange={(v) => set("channel", v || "in_app")}
            options={[{ value: "in_app", label: "In app" }, { value: "email", label: "Email" }, { value: "sms", label: "SMS" }]}
          />
          <label className="field textarea">
            <span>Title *</span>
            <input value={form.title} maxLength="200" required onChange={(e) => set("title", e.target.value)} />
          </label>
          <label className="field textarea">
            <span>Message *</span>
            <textarea rows="3" value={form.message} required onChange={(e) => set("message", e.target.value)} />
          </label>
        </div>
        <fieldset>
          <legend>Send to ({form.user_ids.length} selected)</legend>
          <label className="check">
            <input type="checkbox" disabled={!users.data} checked={everyone} onChange={() => set("user_ids", everyone ? [] : users.data.map((u) => u.id))} />
            <strong>Select all</strong>
          </label>
          <div className="user-list">
            {users.data?.map((u) => (
              <label key={u.id} className="check">
                <input
                  type="checkbox"
                  checked={form.user_ids.includes(u.id)}
                  onChange={(e) =>
                    set("user_ids", e.target.checked ? [...form.user_ids, u.id] : form.user_ids.filter((x) => x !== u.id))
                  }
                />
                {u.username}
              </label>
            ))}
          </div>
        </fieldset>
        <Message {...notice} />
        <button type="submit">Send</button>
      </form>

      <h2>Sent</h2>
      <Message error={history.error || users.error} loading={history.loading} />
      <Table
        rows={history.data}
        columns={[
          { key: "title", label: "Title" },
          { key: "channel", label: "Channel", render: (r) => <Badge value={r.channel} /> },
          { key: "created_at", label: "Date", render: (r) => new Date(r.created_at).toLocaleString() },
        ]}
        actions={(r) => <button className="link danger" onClick={() => remove(r)}>Delete</button>}
      />
    </section>
  );
}

import { useState } from "react";
import { api } from "../api";
import { useAuth } from "../auth";
import FormModal from "../components/FormModal";
import { Badge, Message, Table } from "../components/ui";
import { useFetch, useOptions } from "../useData";

const FIELDS = [
  { name: "from_date", label: "From", type: "date", required: true },
  { name: "to_date", label: "To", type: "date", required: true },
  { name: "reason", label: "Reason", type: "textarea", required: true },
];

export default function Leave() {
  const { user } = useAuth();
  const admin = user.role === "admin";
  const { data, error, loading, reload } = useFetch("/attendance/leave-requests?limit=500");
  const { label } = useOptions(admin ? ["users"] : []);
  const [open, setOpen] = useState(false);
  const [notice, setNotice] = useState({});

  async function run(path, method, success) {
    try {
      await api(path, { method });
      setNotice({ success });
      reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  async function apply(values) {
    await api("/attendance/leave-requests", { method: "POST", json: values });
    setOpen(false);
    setNotice({ success: "Leave request sent" });
    reload();
  }

  const base = "/attendance/leave-requests";

  return (
    <section>
      <header className="page-head">
        <h1>Leave requests</h1>
        <button onClick={() => setOpen(true)}>Apply for leave</button>
      </header>
      <Message {...notice} />
      <Message error={error} loading={loading} />
      <Table
        rows={data}
        columns={[
          ...(admin ? [{ key: "user_id", label: "User", render: (r) => label("users", r.user_id) }] : []),
          { key: "from_date", label: "From" },
          { key: "to_date", label: "To" },
          { key: "reason", label: "Reason" },
          { key: "status", label: "Status", render: (r) => <Badge value={r.status} /> },
        ]}
        actions={(r) =>
          r.status === "pending" && (
            <>
              {admin && (
                <>
                  <button className="link" onClick={() => run(`${base}/${r.id}/decision?status=approved`, "PATCH", "Approved")}>Approve</button>
                  <button className="link danger" onClick={() => run(`${base}/${r.id}/decision?status=rejected`, "PATCH", "Rejected")}>Reject</button>
                </>
              )}
              {r.user_id === user.id && (
                <button className="link danger" onClick={() => run(`${base}/${r.id}`, "DELETE", "Request cancelled")}>Cancel</button>
              )}
            </>
          )
        }
      />
      {open && (
        <FormModal title="Apply for leave" fields={FIELDS} onSave={apply} onClose={() => setOpen(false)} />
      )}
    </section>
  );
}

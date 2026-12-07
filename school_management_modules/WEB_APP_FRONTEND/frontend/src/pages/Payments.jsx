import { useState } from "react";
import { api } from "../api";
import FormModal from "../components/FormModal";
import { Badge, Message, Table } from "../components/ui";
import { useFetch, useOptions } from "../useData";

const FIELDS = [
  { name: "student_fee_id", label: "Student fee", type: "ref", source: "studentFees", required: true },
  { name: "amount_paid", label: "Amount (₹)", type: "decimal", required: true },
  { name: "payment_mode", label: "Mode", type: "select", required: true,
    options: ["cash", "card", "upi", "bank_transfer", "cheque"] },
  { name: "transaction_ref", label: "Transaction reference", type: "text" },
  { name: "status", label: "Status", type: "select", options: ["success", "pending"] },
];

// Payments cannot be edited or deleted. Only their status can change.
const NEXT = { pending: ["success", "failed"], success: ["refunded"] };

export default function Payments() {
  const { data, error, loading, reload } = useFetch("/fees/payments?limit=500");
  const { label, options } = useOptions(["studentFees"]);
  const [open, setOpen] = useState(false);
  const [notice, setNotice] = useState({});

  async function create(values) {
    const payment = await api("/fees/payments", { method: "POST", json: values });
    setOpen(false);
    setNotice({ success: `Payment saved. Receipt ${payment.receipt_no}` });
    reload();
  }

  async function change(row, status) {
    if (!window.confirm(`Change this payment to ${status}?`)) return;
    try {
      await api(`/fees/payments/${row.id}/status?status=${status}`, { method: "PATCH" });
      setNotice({ success: "Status updated" });
      reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
  }

  return (
    <section>
      <header className="page-head">
        <h1>Payments</h1>
        <button onClick={() => setOpen(true)}>Record payment</button>
      </header>
      <Message {...notice} />
      <Message error={error} loading={loading} />
      <Table
        rows={data}
        columns={[
          { key: "receipt_no", label: "Receipt" },
          { key: "student_fee_id", label: "Student fee", render: (r) => label("studentFees", r.student_fee_id) },
          { key: "amount_paid", label: "Amount (₹)" },
          { key: "payment_mode", label: "Mode" },
          { key: "payment_date", label: "Date", render: (r) => new Date(r.payment_date).toLocaleString() },
          { key: "status", label: "Status", render: (r) => <Badge value={r.status} /> },
        ]}
        actions={(r) =>
          NEXT[r.status]?.map((s) => (
            <button key={s} className="link" onClick={() => change(r, s)}>Mark {s}</button>
          ))
        }
      />
      {open && (
        <FormModal title="Record payment" fields={FIELDS} options={options} onSave={create} onClose={() => setOpen(false)} />
      )}
    </section>
  );
}

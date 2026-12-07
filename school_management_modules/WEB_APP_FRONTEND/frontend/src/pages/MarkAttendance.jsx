import { useState } from "react";
import { api } from "../api";
import { useAuth } from "../auth";
import { Badge, Message, Select, Table } from "../components/ui";
import { useFetch, useOptions } from "../useData";

const today = () => new Date().toLocaleDateString("en-CA"); // YYYY-MM-DD, local time

// Mark attendance for a whole class in one go
export default function MarkAttendance() {
  const { user } = useAuth();
  const { label, options } = useOptions(["classes", "students", "teachers"]);
  const [classId, setClassId] = useState("");
  const [date, setDate] = useState(today);
  const [teacherId, setTeacherId] = useState("");
  const [choices, setChoices] = useState({});
  const [notice, setNotice] = useState({});
  const [saving, setSaving] = useState(false);

  const enrolled = useFetch(classId ? `/student/enrollments?class_id=${classId}&limit=500` : null);
  const marked = useFetch(
    classId && date
      ? `/attendance/student-attendance?class_id=${classId}&attendance_date=${date}&limit=500`
      : null
  );

  const done = new Map(marked.data?.map((r) => [r.student_id, r.status]));
  const rows =
    enrolled.data && marked.data
      ? enrolled.data.filter((e) => e.status === "active").map((e) => ({ ...e, id: e.student_id }))
      : null;
  const pending = rows?.filter((r) => !done.has(r.student_id)) ?? [];

  function reset(setter) {
    return (value) => {
      setter(value);
      setChoices({});
      setNotice({});
    };
  }

  async function save() {
    if (user.role === "admin" && !teacherId) {
      setNotice({ error: "Select the teacher who marked attendance" });
      return;
    }
    setSaving(true);
    try {
      const body = pending.map((r) => ({
        student_id: r.student_id,
        class_id: Number(classId),
        attendance_date: date,
        status: choices[r.student_id] ?? "present",
        ...(user.role === "admin" && { marked_by: Number(teacherId) }),
      }));
      await api("/attendance/student-attendance/bulk", { method: "POST", json: body });
      setNotice({ success: `Attendance saved for ${body.length} student(s)` });
      marked.reload();
    } catch (e) {
      setNotice({ error: e.message });
    }
    setSaving(false);
  }

  return (
    <section>
      <h1>Mark attendance</h1>
      <div className="toolbar">
        <Select label="Class" value={classId} onChange={reset(setClassId)} options={options("classes")} />
        <label className="field">
          <span>Date</span>
          <input type="date" value={date} max={today()} onChange={(e) => reset(setDate)(e.target.value)} />
        </label>
        {user.role === "admin" && (
          <Select label="Marked by" value={teacherId} onChange={setTeacherId} options={options("teachers")} />
        )}
      </div>
      <Message {...notice} />
      <Message error={enrolled.error || marked.error} loading={enrolled.loading || marked.loading} />
      <Table
        rows={rows}
        empty="No students are enrolled in this class"
        columns={[
          { key: "roll_no", label: "Roll no" },
          { key: "student", label: "Student", render: (r) => label("students", r.student_id) },
          {
            key: "status",
            label: "Status",
            render: (r) =>
              done.has(r.student_id) ? (
                <Badge value={done.get(r.student_id)} />
              ) : (
                <select
                  aria-label="Attendance status"
                  value={choices[r.student_id] ?? "present"}
                  onChange={(e) => setChoices({ ...choices, [r.student_id]: e.target.value })}
                >
                  {["present", "absent", "late", "leave"].map((s) => <option key={s}>{s}</option>)}
                </select>
              ),
          },
        ]}
      />
      {pending.length > 0 && (
        <button onClick={save} disabled={saving}>
          {saving ? "Saving…" : `Save attendance (${pending.length})`}
        </button>
      )}
    </section>
  );
}

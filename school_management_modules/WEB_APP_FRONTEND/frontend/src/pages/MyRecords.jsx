import { useAuth } from "../auth";
import { Badge, Message, Table } from "../components/ui";
import { useFetch } from "../useData";

export function MyProfile() {
  const { user } = useAuth();
  const path = user.role === "student" ? "/student/students/me" : "/teacher/teachers/me";
  const { data, error, loading } = useFetch(path);
  const hidden = ["id", "user_id", "created_at", "updated_at", "photo_url"];
  return (
    <section>
      <h1>My profile</h1>
      <Message error={error} loading={loading} />
      {data && (
        <dl className="card profile">
          {Object.entries(data)
            .filter(([key]) => !hidden.includes(key))
            .map(([key, value]) => (
              <div key={key}>
                <dt>{key.replaceAll("_", " ")}</dt>
                <dd>{value ?? "—"}</dd>
              </div>
            ))}
        </dl>
      )}
    </section>
  );
}

export function MyAttendance() {
  const { user } = useAuth();
  const student = user.role === "student";
  const { data, error, loading } = useFetch(
    student ? "/attendance/student-attendance/me" : "/attendance/teacher-attendance/me"
  );
  const attended = data?.filter((r) => ["present", "late"].includes(r.status)).length;
  return (
    <section>
      <h1>My attendance</h1>
      <Message error={error} loading={loading} />
      {data?.length > 0 && (
        <p>Attended <strong>{attended}</strong> of {data.length} days ({Math.round((attended * 100) / data.length)}%)</p>
      )}
      <Table
        rows={data}
        columns={[
          { key: "attendance_date", label: "Date" },
          { key: "status", label: "Status", render: (r) => <Badge value={r.status} /> },
          { key: "remarks", label: "Remarks" },
        ]}
      />
    </section>
  );
}

export function MyFees() {
  const { data, error, loading } = useFetch("/fees/student-fees/me");
  return (
    <section>
      <h1>My fees</h1>
      <Message error={error} loading={loading} />
      <Table
        rows={data}
        columns={[
          { key: "id", label: "Fee no" },
          { key: "amount_due", label: "Amount (₹)" },
          { key: "discount", label: "Discount (₹)" },
          { key: "fine", label: "Fine (₹)" },
          { key: "due_date", label: "Due date" },
          { key: "status", label: "Status", render: (r) => <Badge value={r.status} /> },
        ]}
      />
    </section>
  );
}

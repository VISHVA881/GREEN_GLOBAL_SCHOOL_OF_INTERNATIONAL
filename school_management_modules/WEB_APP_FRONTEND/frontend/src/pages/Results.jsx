import { useState } from "react";
import { useAuth } from "../auth";
import { Badge, Message, Select, Table } from "../components/ui";
import { useFetch, useOptions } from "../useData";

export default function Results() {
  const { user } = useAuth();
  const student = user.role === "student";
  const { label, options } = useOptions(student ? ["exams", "subjects"] : ["exams", "subjects", "students"]);
  const [examId, setExamId] = useState("");
  const [studentId, setStudentId] = useState("");

  let path = null;
  if (examId && student) path = `/exam/results/me?exam_id=${examId}`;
  if (examId && studentId) path = `/exam/results/students/${studentId}?exam_id=${examId}`;
  const { data, error, loading } = useFetch(path);

  return (
    <section>
      <h1>{student ? "My results" : "Results"}</h1>
      <div className="toolbar">
        <Select label="Exam" value={examId} onChange={setExamId} options={options("exams")} />
        {!student && (
          <Select label="Student" value={studentId} onChange={setStudentId} options={options("students")} />
        )}
      </div>
      <Message error={error} loading={loading} />
      {data && (
        <>
          <div className="cards">
            <div className="card stat"><strong>{data.total} / {data.maximum}</strong><span>Total</span></div>
            <div className="card stat"><strong>{data.percentage}%</strong><span>Percentage</span></div>
            <div className="card stat"><strong>{data.grade ?? "—"}</strong><span>Grade</span></div>
            <div className="card stat"><strong><Badge value={data.result} /></strong><span>Result</span></div>
          </div>
          <Table
            rows={data.subjects}
            columns={[
              { key: "subject_id", label: "Subject", render: (r) => label("subjects", r.subject_id) },
              { key: "marks_obtained", label: "Marks", render: (r) => (r.is_absent ? "Absent" : r.marks_obtained) },
              { key: "max_marks", label: "Out of" },
              { key: "passed", label: "Result", render: (r) => <Badge value={r.passed ? "pass" : "fail"} /> },
            ]}
          />
        </>
      )}
    </section>
  );
}

import { Link } from "react-router-dom";
import { useAuth } from "../auth";
import { useFetch } from "../useData";

function Card({ title, path, to }) {
  const { data, error } = useFetch(`${path}?limit=500`);
  let count = "…";
  if (error) count = "—";
  else if (data) count = data.length === 500 ? "500+" : data.length;
  return (
    <Link className="card stat" to={to}>
      <strong>{count}</strong>
      <span>{title}</span>
    </Link>
  );
}

const CARDS = [
  { title: "Students", path: "/student/students", to: "/students", roles: ["admin", "teacher", "accountant"] },
  { title: "Teachers", path: "/teacher/teachers", to: "/teachers", roles: ["admin", "teacher", "accountant"] },
  { title: "Classes", path: "/course/classes", to: "/classes", roles: ["admin", "teacher", "student", "accountant"] },
  { title: "Subjects", path: "/course/subjects", to: "/subjects", roles: ["admin", "teacher", "student"] },
  { title: "Exams", path: "/exam/exams", to: "/exams", roles: ["admin", "teacher", "student"] },
  { title: "Student fees", path: "/fees/student-fees", to: "/student-fees", roles: ["admin", "accountant"] },
];

export default function Dashboard() {
  const { user } = useAuth();
  return (
    <section>
      <h1>Dashboard</h1>
      <p>You are signed in as <strong>{user.role}</strong>.</p>
      <div className="cards">
        {CARDS.filter((c) => c.roles.includes(user.role)).map((c) => <Card key={c.title} {...c} />)}
        {user.role === "parent" && <p>Use the menu to view notifications and leave requests.</p>}
      </div>
    </section>
  );
}

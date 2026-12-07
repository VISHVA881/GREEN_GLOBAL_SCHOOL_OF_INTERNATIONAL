import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./auth";
import Layout from "./components/Layout";
import { RESOURCES, canRead } from "./config/resources";
import Dashboard from "./pages/Dashboard";
import Leave from "./pages/Leave";
import Login from "./pages/Login";
import MarkAttendance from "./pages/MarkAttendance";
import { MyAttendance, MyFees, MyProfile } from "./pages/MyRecords";
import { Inbox, SendNotification } from "./pages/Notifications";
import Payments from "./pages/Payments";
import ResourcePage from "./pages/ResourcePage";
import Results from "./pages/Results";

// Pages that are not simple tables, with the roles that may open them
const SPECIAL = [
  { group: "My space", title: "My profile", path: "/my-profile", roles: ["student", "teacher"], element: <MyProfile /> },
  { group: "My space", title: "My attendance", path: "/my-attendance", roles: ["student", "teacher"], element: <MyAttendance /> },
  { group: "My space", title: "My results", path: "/my-results", roles: ["student"], element: <Results /> },
  { group: "My space", title: "My fees", path: "/my-fees", roles: ["student"], element: <MyFees /> },
  { group: "My space", title: "My notifications", path: "/inbox", roles: ["admin", "teacher", "student", "parent", "accountant"], element: <Inbox /> },
  { group: "Attendance", title: "Mark attendance", path: "/mark-attendance", roles: ["admin", "teacher"], element: <MarkAttendance /> },
  { group: "Attendance", title: "Leave requests", path: "/leave", roles: ["admin", "teacher", "student", "parent", "accountant"], element: <Leave /> },
  { group: "Examinations", title: "Results", path: "/results", roles: ["admin", "teacher"], element: <Results /> },
  { group: "Fees", title: "Payments", path: "/payments", roles: ["admin", "accountant"], element: <Payments /> },
  { group: "Notifications", title: "Send notification", path: "/send-notification", roles: ["admin"], element: <SendNotification /> },
];

const ORDER = ["My space", "Administration", "Students", "Teachers", "Courses", "Attendance", "Examinations", "Fees", "Notifications"];

export default function App() {
  const { user } = useAuth();

  // Build the menu for the signed-in role
  const menu = user
    ? [
        ...SPECIAL.filter((p) => p.roles.includes(user.role)),
        ...RESOURCES.filter((r) => canRead(r, user.role)).map((r) => ({
          group: r.group,
          title: r.title,
          path: `/${r.key}`,
          element: <ResourcePage key={r.key} resource={r} />,
        })),
      ].sort((a, b) => ORDER.indexOf(a.group) - ORDER.indexOf(b.group))
    : [];

  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route element={user ? <Layout menu={menu} /> : <Navigate to="/login" replace />}>
        <Route index element={<Dashboard />} />
        {menu.map((m) => (
          // the key gives each page fresh state when you switch pages
          <Route key={m.path} path={m.path} element={<div key={m.path}>{m.element}</div>} />
        ))}
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  );
}

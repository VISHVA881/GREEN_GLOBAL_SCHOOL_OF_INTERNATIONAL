import { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import { useAuth } from "../auth";

export default function Layout({ menu }) {
  const { user, logout } = useAuth();
  const [open, setOpen] = useState(false);
  const groups = [...new Set(menu.map((m) => m.group))];

  return (
    <div className="app">
      <header className="topbar">
        <button className="menu-button" onClick={() => setOpen(!open)} aria-expanded={open}>Menu</button>
        <strong>Green Globe International School</strong>
        <span className="who">{user.role}</span>
        <button className="secondary" onClick={logout}>Log out</button>
      </header>
      <nav className={open ? "sidebar open" : "sidebar"} onClick={() => setOpen(false)}>
        <NavLink to="/" end>Dashboard</NavLink>
        {groups.map((group) => (
          <div key={group}>
            <h4>{group}</h4>
            {menu.filter((m) => m.group === group).map((m) => (
              <NavLink key={m.path} to={m.path}>{m.title}</NavLink>
            ))}
          </div>
        ))}
      </nav>
      <main>
        <Outlet />
      </main>
    </div>
  );
}

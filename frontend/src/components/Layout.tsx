import { NavLink, Outlet, useNavigate } from 'react-router-dom';

import { useAuth } from '../context/AuthContext';

export function Layout() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  return (
    <div className="app-shell">
      <header className="app-header">
        <span className="brand">🏋️ Workout Journal</span>
        <nav>
          <NavLink to="/">Dashboard</NavLink>
          <NavLink to="/profile">Profile</NavLink>
        </nav>
        <div className="header-user">
          <span>{user?.profile?.display_name ?? user?.email}</span>
          <button type="button" onClick={handleLogout}>
            Log out
          </button>
        </div>
      </header>
      <main className="app-main">
        <Outlet />
      </main>
    </div>
  );
}

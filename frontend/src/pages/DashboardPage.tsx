import { useAuth } from '../context/AuthContext';

export function DashboardPage() {
  const { user } = useAuth();
  const name = user?.profile?.display_name ?? user?.email;

  return (
    <section>
      <h1>Welcome back, {name} 👋</h1>
      <p className="muted">
        This is your dashboard. Measurement trends, recent workouts and progress charts land
        here as the WBS requirements (1.2–1.6) are implemented.
      </p>
      <div className="card-grid">
        <article className="card placeholder">Body measurements — coming in WBS 1.2</article>
        <article className="card placeholder">Workout journal — coming in WBS 1.3</article>
        <article className="card placeholder">Progress analytics — coming in WBS 1.5</article>
      </div>
    </section>
  );
}

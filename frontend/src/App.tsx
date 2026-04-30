function App() {
  return (
    <main className="page-shell">
      <section className="hero-card">
        <p className="eyebrow">Phase 01 Foundation</p>
        <h1>Cross-Border Fashion Research Agent</h1>
        <p className="lead">
          The frontend and backend foundations are ready for the next MVP steps:
          authentication, jobs, candidate review, and the two-stage agent flow.
        </p>
        <div className="status-grid">
          <article>
            <h2>Frontend</h2>
            <p>React + TypeScript + Vite skeleton is running.</p>
          </article>
          <article>
            <h2>Backend</h2>
            <p>FastAPI health endpoint is available at <code>/health</code>.</p>
          </article>
        </div>
      </section>
    </main>
  );
}

export default App;

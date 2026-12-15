
function MetricCard({ title, value }) {
  return (
    <div className="rounded-xl border border-slate-700 bg-cognistream-card p-6">
      <p className="text-sm text-slate-400">{title}</p>
      <p className="mt-3 text-3xl font-bold text-cognistream-accent">
        {value}
      </p>
    </div>
  );
}

function App() {
  return (
    <div className="min-h-screen bg-cognistream-dark text-slate-100">
      <header className="border-b border-slate-700 px-8 py-5">
        <h1 className="text-2xl font-bold text-cognistream-accent">
          CogniStream
        </h1>
        <p className="mt-1 text-sm text-slate-400">
          Developer Flow-State & Cognitive Load Analytics
        </p>
      </header>

      <main className="mx-auto max-w-7xl px-8 py-10">
        <h2 className="text-2xl font-semibold">Developer Overview</h2>
        <p className="mt-2 text-slate-400">
          Monitor developer activity, workflow patterns and interruptions.
        </p>

        <div className="mt-8 grid gap-6 md:grid-cols-3">
          <MetricCard title="Total Commits" value="0" />
          <MetricCard title="IDE Activity" value="0 hrs" />
          <MetricCard title="Context Switches" value="0" />
        </div>

        <section className="mt-8 rounded-xl border border-slate-700 bg-cognistream-card p-6">
          <h3 className="text-lg font-semibold">Flow State Analytics</h3>
          <p className="mt-3 text-sm text-slate-400">
            Developer activity analytics will appear here as event data is
            collected and processed.
          </p>
        </section>
      </main>
    </div>
  );
}

export default App;

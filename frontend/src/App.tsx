import { useEffect, useState } from "react";
import type { Finding, Summary } from "./types";
import { FindingsTable } from "./Components/FindingsTable";
import { SummaryCard } from "./Components/SummaryCard";
import { SeverityFilter, type SeverityChoice } from "./Components/SeverityFilter";

const API_URL = "http://localhost:8000"; // the kitchen's address

// helper lives outside App: it doesn't need state, so it isn't rebuilt on every redraw
function getJson(path: string) {
  return fetch(`${API_URL}${path}`).then((res) => {
    if (!res.ok) throw new Error(`API returned ${res.status}`);
    return res.json(); // unwrap the plate
  });
}

function App() {
  const [findings, setFindings] = useState<Finding[] | null>(null); // null = not loaded yet
  const [summary, setSummary] = useState<Summary | null>(null);
  const [severity, setSeverity] = useState<SeverityChoice>("all"); // the lifted state
  const [error, setError] = useState<string | null>(null);

  // Effect 1: the scoreboard. Fetch once ([] = no dependencies).
  useEffect(() => {
    getJson("/summary")
      .then((data: Summary) => setSummary(data))
      .catch((err: Error) => setError(err.message));
  }, []);

  // Effect 2: the table. Re-fetch every time severity changes ([severity]).
  useEffect(() => {
    const query = severity === "all" ? "" : `?severity=${severity}`;
    getJson(`/findings${query}`)
      .then((data: Finding[]) => setFindings(data))
      .catch((err: Error) => setError(err.message));
  }, [severity]);

  if (error) return <p role="alert">Could not load findings: {error}</p>;

  return (
    <main>
      <h1>IAM Audit Dashboard</h1>

      {summary && ( // scoreboard always shows totals, whatever the filter
        <section
          aria-label="Findings by severity"
          style={{ display: "flex", gap: "16px", justifyContent: "center", margin: "16px 0" }}
        >
          <SummaryCard label="Total" count={summary.total} />
          <SummaryCard label="Critical" count={summary.critical} accent="#b91c1c" />
          <SummaryCard label="High" count={summary.high} accent="#c2410c" />
          <SummaryCard label="Medium" count={summary.medium} accent="#a16207" />
        </section>
      )}

      {/* hand the dropdown the current value AND the setter */}
      <SeverityFilter value={severity} onChange={setSeverity} />

      {findings === null ? (
        <p>Loading findings…</p>
      ) : (
        <>
          <p>{findings.length} findings</p>
          <FindingsTable findings={findings} />
        </>
      )}
    </main>
  );
}

export default App;
import { useEffect, useState } from "react";
import type { Finding, Summary } from "./types";
import { FindingsTable } from "./Components/FindingsTable";
import { SummaryCard } from "./Components/SummaryCard";

const API_URL = "http://localhost:8000"; // the kitchen's address

function App() {
  // four notepads: the findings, the scoreboard, "is the waiter still gone?", and "what went wrong?"
  const [findings, setFindings] = useState<Finding[]>([]);
  const [summary, setSummary] = useState<Summary | null>(null); // null = not loaded yet
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    // one helper so we don't write the fetch + error check twice
    const getJson = (path: string) =>
      fetch(`${API_URL}${path}`).then((res) => {
        if (!res.ok) throw new Error(`API returned ${res.status}`);
        return res.json(); // unwrap the plate
      });

    // send both waiters at once; continue only when BOTH are back
    Promise.all([getJson("/findings"), getJson("/summary")])
      .then(([findingsData, summaryData]: [Finding[], Summary]) => {
        setFindings(findingsData); // write on the notepads, which redraws
        setSummary(summaryData);
      })
      .catch((err: Error) => setError(err.message)) // network down or bad status on either call
      .finally(() => setLoading(false)); // either way, the waiters are back
  }, []); // [] = run once, when the table is first set

  if (loading) return <p>Loading findings…</p>;
  if (error) return <p role="alert">Could not load findings: {error}</p>;

  return (
    <main>
      <h1>IAM Audit Dashboard</h1>

      {summary && ( // only draw the scoreboard once summary has arrived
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

      <p>{findings.length} findings</p>
      <FindingsTable findings={findings} />
    </main>
  );
}

export default App;
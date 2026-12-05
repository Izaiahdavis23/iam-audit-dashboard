import { useEffect, useState } from "react";
import type { Finding } from "./types";
import { FindingsTable } from "./Components/FindingsTable";
const API_URL = "http://localhost:8000"; // the kitchen's address

function App() {
  // three notepads: the data, "is the waiter still gone?", and "what went wrong?"
  const [findings, setFindings] = useState<Finding[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API_URL}/findings`) // waiter walks to the kitchen
      .then((res) => {
        if (!res.ok) throw new Error(`API returned ${res.status}`);
        return res.json(); // unwrap the plate
      })
      .then((data: Finding[]) => setFindings(data)) // write on the notepad, which redraws
      .catch((err: Error) => setError(err.message)) // network down or bad status
      .finally(() => setLoading(false)); // either way, the waiter is back
  }, []); // [] = run once, when the table is first set

  if (loading) return <p>Loading findings…</p>;
  if (error) return <p role="alert">Could not load findings: {error}</p>;

  return (
    <main>
      <h1>IAM Audit Dashboard</h1>
      <p>{findings.length} findings</p>
            <FindingsTable findings={findings} />
    </main>
  );
}

export default App;
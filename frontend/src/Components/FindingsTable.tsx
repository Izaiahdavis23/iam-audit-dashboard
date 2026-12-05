import type { Finding } from "../types"; // ../ = go up one folder to src/
import { SeverityBadge } from "./SeverityBadge";
// The "order slip": what this component needs to be handed
interface FindingsTableProps {
  findings: Finding[];
}

// { findings } pulls the prop out of the slip
export function FindingsTable({ findings }: FindingsTableProps) {
  if (findings.length === 0) {
    return <p>No findings. Every user passed the audit.</p>;
  }

  return (
    <table>
      <caption>IAM audit findings</caption>{/* screen readers announce this */}
      <thead>
        <tr>
          <th scope="col">User</th>
          <th scope="col">Rule</th>
          <th scope="col">Severity</th>
          <th scope="col">Detail</th>
        </tr>
      </thead>
      <tbody>
        {findings.map((f) => (
          <tr key={f.id}>
            <td>{f.user_name}</td>
            <td>{f.rule}</td>
     <td><SeverityBadge severity={f.severity} /></td>
            <td>{f.detail}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
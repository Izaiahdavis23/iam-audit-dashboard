import type { Severity } from "../types";

// the 3 severities plus "all"
export type SeverityChoice = Severity | "all";

interface SeverityFilterProps {
  value: SeverityChoice;                    // what's selected now (App owns it)
  onChange: (next: SeverityChoice) => void; // how we tell App the customer changed it
}

export function SeverityFilter({ value, onChange }: SeverityFilterProps) {
  return (
    <label>
      Show severity:{" "}
      {/* controlled input: React decides what's selected, not the browser */}
      <select value={value} onChange={(e) => onChange(e.target.value as SeverityChoice)}>
        <option value="all">All</option>
        <option value="critical">Critical</option>
        <option value="high">High</option>
        <option value="medium">Medium</option>
      </select>
    </label>
  );
}
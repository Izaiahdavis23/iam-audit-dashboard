export type Severity = "critical" | "high" | "medium";

export interface Finding {
  id: number;
  user_name: string;
  rule: string;
  severity: Severity;
  detail: string;
}
// "import type" brings in only the type, not any code. Vite's settings require it for types.
import type { Severity } from "../types";

// One color per severity. Record<Severity, string> makes TS error if you forget one.
const COLORS: Record<Severity, string> = {
  critical: "#b91c1c", // dark red
  high: "#c2410c",     // dark orange
  medium: "#a16207",   // dark amber (dark enough that white text stays readable)
};

// Props = this component's inputs. It needs exactly one: which severity to show.
type SeverityBadgeProps = { severity: Severity };

// A component is just a function: props in, JSX out.
export function SeverityBadge({ severity }: SeverityBadgeProps) {
  return (
    <span
      style={{
        backgroundColor: COLORS[severity], // look up the color for this severity
        color: "white",
        padding: "2px 8px",
        borderRadius: "999px",            // pill shape
        fontSize: "0.8rem",
        fontWeight: 600,
        textTransform: "uppercase",
      }}
    >
      {severity}{/* the word is always shown, so color isn't the only signal (accessibility) */}
    </span>
  );
}
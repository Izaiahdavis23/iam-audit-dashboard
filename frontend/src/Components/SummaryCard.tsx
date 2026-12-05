// The order slip: a label, a number, and an optional accent color
interface SummaryCardProps {
  label: string;
  count: number;
  accent?: string; // ? = optional. If it's left out, the gray default below is used
}

export function SummaryCard({ label, count, accent = "#6b7280" }: SummaryCardProps) {
  return (
    <div
      style={{
        borderTop: `4px solid ${accent}`, // colored stripe across the top
        borderRadius: "8px",
        padding: "12px 20px",
        minWidth: "110px",
        background: "rgba(255, 255, 255, 0.05)", // faint card on the dark background
      }}
    >
      <div style={{ fontSize: "2rem", fontWeight: 700 }}>{count}</div>
      <div style={{ fontSize: "0.85rem", opacity: 0.8 }}>{label}</div>
    </div>
  );
}
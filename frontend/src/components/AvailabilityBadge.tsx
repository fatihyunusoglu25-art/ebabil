import { Availability } from "@/types";

export function AvailabilityBadge({ availability }: { availability?: Availability | null }) {
  const open = availability?.is_open ?? true;
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-full px-3 py-1 text-xs ${open ? "bg-foreground/10 text-foreground" : "bg-red-900/50 text-red-100"}`}
    >
      <span className={`h-2 w-2 rounded-full ${open ? "bg-emerald-400" : "bg-red-400"}`} />
      {open ? availability?.message ?? "Bu dönem için açık." : availability?.message ?? "Şu an kapalı"}
    </span>
  );
}

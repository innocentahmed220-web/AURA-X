import type { HealthResponse } from "../lib/api";

interface Props {
  health: HealthResponse | null;
  error: string | null;
}

export default function StatusBar({ health, error }: Props) {
  const online = !!health && !error;
  return (
    <footer className="flex items-center gap-3 border-t border-white/10 bg-aura-panel px-4 py-2 text-xs text-gray-400">
      <span className="flex items-center gap-1.5">
        <span
          className={`h-2 w-2 rounded-full ${online ? "bg-emerald-400" : "bg-rose-500"}`}
          aria-hidden
        />
        {online ? `Backend online · v${health?.version}` : "Backend offline"}
      </span>
      {health && (
        <span className="ml-auto flex gap-3">
          {Object.entries(health.modules).map(([name, state]) => (
            <span key={name} className="capitalize">
              {name}:{" "}
              <span className={state === "ready" ? "text-emerald-400" : "text-amber-400"}>
                {state}
              </span>
            </span>
          ))}
        </span>
      )}
    </footer>
  );
}

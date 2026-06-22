const FEATURES = [
  { icon: "🗣️", label: "Voice", desc: "Whisper + Piper" },
  { icon: "💬", label: "Chat", desc: "Qwen3 / Gemma3" },
  { icon: "🧠", label: "Memory", desc: "SQLite + vectors" },
  { icon: "🖥️", label: "Desktop", desc: "Apps & files" },
  { icon: "🌐", label: "Automation", desc: "Browser & GUI" },
];

export default function Sidebar() {
  return (
    <aside className="flex w-60 shrink-0 flex-col gap-1 border-r border-white/10 bg-aura-panel p-4">
      <div className="mb-4">
        <h1 className="bg-gradient-to-r from-aura-accent to-aura-accent2 bg-clip-text text-2xl font-bold text-transparent">
          AURA-X
        </h1>
        <p className="text-xs text-gray-500">Desktop AI Assistant</p>
      </div>
      <nav className="flex flex-col gap-1">
        {FEATURES.map((f) => (
          <div
            key={f.label}
            className="flex items-center gap-3 rounded-lg px-3 py-2 text-sm text-gray-300 hover:bg-white/5"
          >
            <span aria-hidden>{f.icon}</span>
            <div>
              <div className="font-medium">{f.label}</div>
              <div className="text-xs text-gray-500">{f.desc}</div>
            </div>
          </div>
        ))}
      </nav>
      <div className="mt-auto text-[11px] text-gray-600">Owner: MR. Ahmed Raza</div>
    </aside>
  );
}

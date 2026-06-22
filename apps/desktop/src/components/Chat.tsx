import { useRef, useState } from "react";
import { api, type ChatTurn } from "../lib/api";

export default function Chat() {
  const [messages, setMessages] = useState<ChatTurn[]>([
    {
      role: "assistant",
      content: "Hello Boss. AURA-X is ready. (No model loaded yet — responses are placeholders.)",
    },
  ]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  async function send() {
    const text = input.trim();
    if (!text || busy) return;
    const next: ChatTurn[] = [...messages, { role: "user", content: text }];
    setMessages(next);
    setInput("");
    setBusy(true);
    try {
      const res = await api.chat(next);
      setMessages([...next, { role: "assistant", content: res.reply }]);
    } catch (err) {
      setMessages([
        ...next,
        { role: "assistant", content: `Boss, I could not reach the backend. ${String(err)}` },
      ]);
    } finally {
      setBusy(false);
      requestAnimationFrame(() => endRef.current?.scrollIntoView({ behavior: "smooth" }));
    }
  }

  return (
    <section className="flex flex-1 flex-col">
      <div className="flex-1 space-y-4 overflow-y-auto p-6">
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}>
            <div
              className={`max-w-[75%] whitespace-pre-wrap rounded-2xl px-4 py-2 text-sm ${
                m.role === "user"
                  ? "bg-aura-accent text-white"
                  : "bg-white/5 text-gray-200"
              }`}
            >
              {m.content}
            </div>
          </div>
        ))}
        <div ref={endRef} />
      </div>
      <div className="border-t border-white/10 p-4">
        <div className="flex gap-2">
          <input
            className="flex-1 rounded-lg border border-white/10 bg-aura-bg px-4 py-2 text-sm text-gray-100 outline-none focus:border-aura-accent"
            placeholder="Type a command in Urdu or English…"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && send()}
            disabled={busy}
          />
          <button
            className="rounded-lg bg-aura-accent px-5 py-2 text-sm font-medium text-white disabled:opacity-50"
            onClick={send}
            disabled={busy}
          >
            {busy ? "…" : "Send"}
          </button>
        </div>
      </div>
    </section>
  );
}

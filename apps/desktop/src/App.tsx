import { useEffect, useState } from "react";
import Sidebar from "./components/Sidebar";
import Chat from "./components/Chat";
import StatusBar from "./components/StatusBar";
import { api, type HealthResponse } from "./lib/api";

export default function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    const poll = () =>
      api
        .health()
        .then((h) => active && (setHealth(h), setError(null)))
        .catch((e) => active && setError(String(e)));
    poll();
    const id = setInterval(poll, 5000);
    return () => {
      active = false;
      clearInterval(id);
    };
  }, []);

  return (
    <div className="flex h-full flex-col bg-aura-bg text-gray-100">
      <div className="flex flex-1 overflow-hidden">
        <Sidebar />
        <Chat />
      </div>
      <StatusBar health={health} error={error} />
    </div>
  );
}

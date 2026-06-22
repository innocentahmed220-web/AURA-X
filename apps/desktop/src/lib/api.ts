// Thin client for the AURA-X backend (FastAPI).
const BASE_URL = "http://127.0.0.1:8000";

export interface HealthResponse {
  status: string;
  name: string;
  version: string;
  environment: string;
  modules: Record<string, string>;
}

export interface ChatTurn {
  role: "system" | "user" | "assistant";
  content: string;
}

export interface ChatResponse {
  reply: string;
  model_available: boolean;
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...init,
  });
  if (!res.ok) {
    throw new Error(`Request failed (${res.status}): ${await res.text()}`);
  }
  return (await res.json()) as T;
}

export const api = {
  health: () => request<HealthResponse>("/health"),
  chat: (messages: ChatTurn[]) =>
    request<ChatResponse>("/chat", {
      method: "POST",
      body: JSON.stringify({ messages }),
    }),
};

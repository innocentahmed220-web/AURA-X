/// <reference types="vite/client" />

export interface AuraXBridge {
  platform: NodeJS.Platform;
  appVersion: string;
}

declare global {
  interface Window {
    auraX?: AuraXBridge;
  }
}

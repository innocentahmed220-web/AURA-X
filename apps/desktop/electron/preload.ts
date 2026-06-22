import { contextBridge } from "electron";

// Minimal, safe bridge exposed to the renderer. Extend this as IPC handlers are
// added for desktop control features.
contextBridge.exposeInMainWorld("auraX", {
  platform: process.platform,
  appVersion: process.versions.electron,
});

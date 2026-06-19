import axios from "axios";
import type {
  TerrariaServer,
  CreateServerPayload,
  ModInfo,
  LogsResponse,
  DirectoryListing,
  FileResult,
} from "@/types";

const api = axios.create({
  baseURL: "/api",
  timeout: 30000,
});

export const serversApi = {
  list: (): Promise<TerrariaServer[]> => api.get("/servers").then((r) => r.data),

  get: (id: string): Promise<TerrariaServer> =>
    api.get(`/servers/${id}`).then((r) => r.data),

  create: (data: CreateServerPayload): Promise<TerrariaServer> =>
    api.post("/servers", data).then((r) => r.data),

  delete: (id: string, removeData = false): Promise<void> =>
    api.delete(`/servers/${id}?remove_data=${removeData}`),

  start: (id: string): Promise<TerrariaServer> =>
    api.post(`/servers/${id}/start`).then((r) => r.data),

  stop: (id: string): Promise<TerrariaServer> =>
    api.post(`/servers/${id}/stop`).then((r) => r.data),

  restart: (id: string): Promise<TerrariaServer> =>
    api.post(`/servers/${id}/restart`).then((r) => r.data),

  logs: (id: string, tail = 200): Promise<LogsResponse> =>
    api.get(`/servers/${id}/logs?tail=${tail}`).then((r) => r.data),

  command: (id: string, command: string): Promise<void> =>
    api.post(`/servers/${id}/command`, { command }),

  files: (id: string, path = ""): Promise<DirectoryListing | FileResult> =>
    api.get(`/servers/${id}/files?path=${path}`).then((r) => r.data),
};

export const modsApi = {
  list: (): Promise<ModInfo[]> => api.get("/mods").then((r) => r.data),

  get: (id: string): Promise<ModInfo> =>
    api.get(`/mods/${id}`).then((r) => r.data),
};
export interface TerrariaServer {
  id: string;
  name: string;
  server_type: "vanilla" | "calamity";
  status: "creating" | "starting" | "running" | "stopping" | "stopped" | "error";
  port: number;
  max_players: number;
  world_name: string;
  world_size: "small" | "medium" | "large";
  difficulty: "normal" | "expert" | "master" | "journey";
  seed: string | null;
  container_id: string | null;
  created_at: string;
  autostart: boolean;
  motd: string;
  password: string | null;
  mods: string[];
}

export interface CreateServerPayload {
  name: string;
  server_type: "vanilla" | "calamity";
  port?: number;
  max_players?: number;
  world_name?: string;
  world_size?: "small" | "medium" | "large";
  difficulty?: "normal" | "expert" | "master" | "journey";
  seed?: string;
  motd?: string;
  password?: string;
  autostart?: boolean;
}

export interface ModInfo {
  id: string;
  display_name: string;
  description: string;
  server_type: string;
  version: string;
}

export interface FileEntry {
  name: string;
  path: string;
  is_dir: boolean;
  size: number;
}

export interface DirectoryListing {
  type: "directory";
  path: string;
  entries: FileEntry[];
}

export interface FileResult {
  type: "file";
  path: string;
  name: string;
}

export interface LogsResponse {
  logs: string;
}
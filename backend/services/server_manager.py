import os
import json
import shutil
from datetime import datetime
from typing import Optional
from models.server import TerrariaServer, ServerType, ServerStatus, ServerStore
from services.docker_service import DockerService


class ServerManager:
    def __init__(self, data_dir: str, docker_service: DockerService):
        self.store = ServerStore(data_dir)
        self.docker = docker_service
        self._servers: dict[str, TerrariaServer] = {}
        self._load_servers()

    def _load_servers(self):
        self._servers = self.store.load_all()
        for server in self._servers.values():
            if server.container_id and server.status == ServerStatus.RUNNING:
                container_status = self.docker.get_container_status(server.container_id)
                if container_status != "running":
                    server.status = ServerStatus.STOPPED
        self._save_servers()

    def _save_servers(self):
        self.store.save_all(self._servers)

    def list_servers(self) -> list[dict]:
        return [s.to_dict() for s in self._servers.values()]

    def get_server(self, server_id: str) -> Optional[dict]:
        server = self._servers.get(server_id)
        if server:
            return server.to_dict()
        return None

    def create_server(self, data: dict) -> dict:
        server = TerrariaServer(
            name=data.get("name", "New Server"),
            server_type=ServerType(data.get("server_type", "vanilla")),
            port=data.get("port", 7777),
            max_players=data.get("max_players", 8),
            world_name=data.get("world_name", "world"),
            world_size=data.get("world_size", "medium"),
            difficulty=data.get("difficulty", "normal"),
            seed=data.get("seed"),
            motd=data.get("motd", "Welcome!"),
            password=data.get("password"),
            autostart=data.get("autostart", False),
            mods=data.get("mods", []),
        )

        if server.server_type == ServerType.CALAMITY:
            server.mods = ["CalamityMod"]

        server_dir = self.store.get_server_dir(server.id)
        server.status = ServerStatus.STOPPED
        self._servers[server.id] = server
        self._save_servers()
        return server.to_dict()

    def start_server(self, server_id: str) -> Optional[dict]:
        server = self._servers.get(server_id)
        if not server:
            return None

        server_dir = self.store.get_server_dir(server.id)

        if not server.container_id or not self.docker.container_exists(server.container_id):
            try:
                container = self.docker.create_container(server, server_dir)
                server.container_id = container.id
            except Exception as e:
                server.status = ServerStatus.ERROR
                self._save_servers()
                raise Exception(f"Failed to create container: {e}")

        server.status = ServerStatus.STARTING
        self._save_servers()

        if self.docker.start_container(server.container_id):
            server.status = ServerStatus.RUNNING
        else:
            server.status = ServerStatus.ERROR

        self._save_servers()
        return server.to_dict()

    def stop_server(self, server_id: str) -> Optional[dict]:
        server = self._servers.get(server_id)
        if not server or not server.container_id:
            return None

        server.status = ServerStatus.STOPPING
        self._save_servers()

        if self.docker.stop_container(server.container_id):
            server.status = ServerStatus.STOPPED
        else:
            server.status = ServerStatus.ERROR

        self._save_servers()
        return server.to_dict()

    def restart_server(self, server_id: str) -> Optional[dict]:
        server = self._servers.get(server_id)
        if not server or not server.container_id:
            return None

        if self.docker.restart_container(server.container_id):
            server.status = ServerStatus.RUNNING
        else:
            server.status = ServerStatus.ERROR

        self._save_servers()
        return server.to_dict()

    def delete_server(self, server_id: str, remove_data: bool = False) -> bool:
        server = self._servers.get(server_id)
        if not server:
            return False

        if server.container_id:
            self.docker.stop_container(server.container_id)
            self.docker.remove_container(server.container_id, force=True)

        if remove_data:
            server_dir = self.store.get_server_dir(server.id)
            if os.path.exists(server_dir):
                shutil.rmtree(server_dir)

        del self._servers[server_id]
        self._save_servers()
        return True

    def get_server_logs(self, server_id: str, tail: int = 200) -> Optional[str]:
        server = self._servers.get(server_id)
        if not server or not server.container_id:
            return None
        return self.docker.get_container_logs(server.container_id, tail)

    def send_command(self, server_id: str, command: str) -> bool:
        server = self._servers.get(server_id)
        if not server or not server.container_id:
            return False
        return self.docker.send_command(server.container_id, command)

    def get_server_files(self, server_id: str, subpath: str = "") -> Optional[dict]:
        server = self._servers.get(server_id)
        if not server:
            return None

        server_dir = self.store.get_server_dir(server.id)
        target = os.path.join(server_dir, subpath)

        if not os.path.exists(target) or not os.path.abspath(target).startswith(
            os.path.abspath(server_dir)
        ):
            return None

        if os.path.isfile(target):
            return {"type": "file", "path": target, "name": os.path.basename(target)}

        entries = []
        for entry in os.listdir(target):
            full = os.path.join(target, entry)
            entries.append(
                {
                    "name": entry,
                    "path": os.path.relpath(full, server_dir),
                    "is_dir": os.path.isdir(full),
                    "size": os.path.getsize(full) if os.path.isfile(full) else 0,
                }
            )
        return {"type": "directory", "path": subpath, "entries": entries}

    def get_server_status(self, server_id: str) -> Optional[str]:
        server = self._servers.get(server_id)
        if not server or not server.container_id:
            return None
        return self.docker.get_container_status(server.container_id)
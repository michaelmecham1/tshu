from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from datetime import datetime
import json
import os
import uuid


class ServerType(Enum):
    VANILLA = "vanilla"
    CALAMITY = "calamity"


class ServerStatus(Enum):
    CREATING = "creating"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    STOPPED = "stopped"
    ERROR = "error"


@dataclass
class TerrariaServer:
    id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])
    name: str = "New Server"
    server_type: ServerType = ServerType.VANILLA
    status: ServerStatus = ServerStatus.STOPPED
    port: int = 7777
    max_players: int = 8
    world_name: str = "world"
    world_size: str = "medium"
    difficulty: str = "normal"
    seed: Optional[str] = None
    container_id: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    autostart: bool = False
    motd: str = "Welcome to the server!"
    password: Optional[str] = None
    mods: list = field(default_factory=list)

    def to_dict(self):
        d = {
            "id": self.id,
            "name": self.name,
            "server_type": self.server_type.value,
            "status": self.status.value,
            "port": self.port,
            "max_players": self.max_players,
            "world_name": self.world_name,
            "world_size": self.world_size,
            "difficulty": self.difficulty,
            "seed": self.seed,
            "container_id": self.container_id,
            "created_at": self.created_at,
            "autostart": self.autostart,
            "motd": self.motd,
            "password": "***" if self.password else None,
            "mods": self.mods,
        }
        return d

    @classmethod
    def from_dict(cls, data: dict):
        data["server_type"] = ServerType(data["server_type"])
        data["status"] = ServerStatus(data.get("status", "stopped"))
        return cls(**data)


class ServerStore:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.servers_file = os.path.join(data_dir, "servers.json")
        os.makedirs(data_dir, exist_ok=True)

    def load_all(self) -> dict[str, TerrariaServer]:
        if not os.path.exists(self.servers_file):
            return {}
        with open(self.servers_file, "r") as f:
            data = json.load(f)
        return {sid: TerrariaServer.from_dict(s) for sid, s in data.items()}

    def save_all(self, servers: dict[str, TerrariaServer]):
        with open(self.servers_file, "w") as f:
            json.dump({sid: s.to_dict() for sid, s in servers.items()}, f, indent=2)

    def get_server_dir(self, server_id: str) -> str:
        path = os.path.join(self.data_dir, "servers", server_id)
        os.makedirs(path, exist_ok=True)
        return path
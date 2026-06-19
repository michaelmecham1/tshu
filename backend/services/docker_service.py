import docker
import os
import shutil
from typing import Optional
from docker.models.containers import Container
from config import VANILLA_IMAGE, CALAMITY_IMAGE, NETWORK_NAME
from models.server import TerrariaServer, ServerType, ServerStatus


class DockerService:
    def __init__(self):
        self.client = docker.from_env()
        self._ensure_network()

    def _ensure_network(self):
        try:
            self.client.networks.get(NETWORK_NAME)
        except docker.errors.NotFound:
            self.client.networks.create(NETWORK_NAME, driver="bridge")

    def _get_image(self, server_type: ServerType) -> str:
        if server_type == ServerType.CALAMITY:
            return CALAMITY_IMAGE
        return VANILLA_IMAGE

    def create_container(self, server: TerrariaServer, server_dir: str) -> Container:
        image = self._get_image(server.server_type)
        world_path = "/root/.local/share/Terraria/Worlds"

        environment = {
            "WORLD_NAME": server.world_name,
            "WORLD_SIZE": server.world_size,
            "DIFFICULTY": server.difficulty,
            "MAX_PLAYERS": str(server.max_players),
            "MOTD": server.motd,
        }

        if server.seed:
            environment["SEED"] = server.seed
        if server.password:
            environment["PASSWORD"] = server.password

        volumes = {
            os.path.abspath(server_dir): {"bind": world_path, "mode": "rw"}
        }

        if server.server_type == ServerType.CALAMITY:
            mods_dir = os.path.join(server_dir, "mods")
            os.makedirs(mods_dir, exist_ok=True)
            volumes[os.path.abspath(mods_dir)] = {
                "bind": "/root/.local/share/Terraria/Mods",
                "mode": "rw",
            }

        container = self.client.containers.create(
            image=image,
            name=f"tshu-{server.id}",
            environment=environment,
            ports={f"{server.port}/tcp": server.port},
            volumes=volumes,
            network=NETWORK_NAME,
            detach=True,
            stdin_open=True,
            tty=True,
        )

        self.client.networks.get(NETWORK_NAME).connect(container)
        return container

    def start_container(self, container_id: str) -> bool:
        try:
            container = self.client.containers.get(container_id)
            container.start()
            return True
        except docker.errors.NotFound:
            return False
        except docker.errors.APIError:
            return False

    def stop_container(self, container_id: str, timeout: int = 30) -> bool:
        try:
            container = self.client.containers.get(container_id)
            container.stop(timeout=timeout)
            return True
        except docker.errors.NotFound:
            return False
        except docker.errors.APIError:
            return False

    def restart_container(self, container_id: str, timeout: int = 30) -> bool:
        try:
            container = self.client.containers.get(container_id)
            container.restart(timeout=timeout)
            return True
        except docker.errors.NotFound:
            return False
        except docker.errors.APIError:
            return False

    def remove_container(self, container_id: str, force: bool = False) -> bool:
        try:
            container = self.client.containers.get(container_id)
            container.remove(force=force)
            return True
        except docker.errors.NotFound:
            return False
        except docker.errors.APIError:
            return False

    def get_container_status(self, container_id: str) -> Optional[str]:
        try:
            container = self.client.containers.get(container_id)
            container.reload()
            return container.status
        except docker.errors.NotFound:
            return None

    def get_container_logs(self, container_id: str, tail: int = 200) -> str:
        try:
            container = self.client.containers.get(container_id)
            logs = container.logs(tail=tail)
            return logs.decode("utf-8", errors="replace")
        except docker.errors.NotFound:
            return ""

    def send_command(self, container_id: str, command: str) -> bool:
        try:
            container = self.client.containers.get(container_id)
            socket = container.attach_socket()
            socket.send((command + "\n").encode("utf-8"))
            socket.close()
            return True
        except Exception:
            return False

    def container_exists(self, container_id: str) -> bool:
        try:
            self.client.containers.get(container_id)
            return True
        except docker.errors.NotFound:
            return False
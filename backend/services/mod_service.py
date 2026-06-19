import json
import os
from models.server import ServerStore

MODS_MANIFEST = "mods_manifest.json"

AVAILABLE_MODS = {
    "CalamityMod": {
        "display_name": "Calamity Mod",
        "description": "Adds thousands of items, bosses, and biomes. The premier Terraria content mod.",
        "server_type": "calamity",
        "version": "2.0.0.0",
    },
    "CalamityModMusic": {
        "display_name": "Calamity Mod Music",
        "description": "Adds custom music for Calamity Mod bosses and events.",
        "server_type": "calamity",
        "version": "2.0.0.0",
    },
}


class ModService:
    def __init__(self, data_dir: str):
        self.data_dir = data_dir
        self.mods_dir = os.path.join(data_dir, "mods")
        os.makedirs(self.mods_dir, exist_ok=True)

    def list_available_mods(self) -> list[dict]:
        return [
            {
                "id": mod_id,
                **mod_info,
            }
            for mod_id, mod_info in AVAILABLE_MODS.items()
        ]

    def get_mod_info(self, mod_id: str) -> dict:
        return AVAILABLE_MODS.get(mod_id, {})

    def install_mod(self, server_id: str, mod_id: str, server_dir: str) -> bool:
        if mod_id == "CalamityMod":
            mods_dir = os.path.join(server_dir, "Mods")
            os.makedirs(mods_dir, exist_ok=True)

            enabled_path = os.path.join(mods_dir, "enabled.json")
            if not os.path.exists(enabled_path):
                with open(enabled_path, "w") as f:
                    json.dump(["CalamityMod"], f)
            else:
                with open(enabled_path, "r") as f:
                    enabled = json.load(f)
                if "CalamityMod" not in enabled:
                    enabled.append("CalamityMod")
                with open(enabled_path, "w") as f:
                    json.dump(enabled, f)

            return True
        return False

    def uninstall_mod(self, server_id: str, mod_id: str, server_dir: str) -> bool:
        mods_dir = os.path.join(server_dir, "Mods")
        enabled_path = os.path.join(mods_dir, "enabled.json")

        if os.path.exists(enabled_path):
            with open(enabled_path, "r") as f:
                enabled = json.load(f)
            if mod_id in enabled:
                enabled.remove(mod_id)
            with open(enabled_path, "w") as f:
                json.dump(enabled, f)
        return True
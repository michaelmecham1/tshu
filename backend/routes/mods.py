from flask import Blueprint, jsonify

from services.mod_service import ModService

mods_bp = Blueprint("mods", __name__, url_prefix="/api/mods")

mod_service: ModService = None


def init_routes(ms: ModService):
    global mod_service
    mod_service = ms


@mods_bp.route("", methods=["GET"])
def list_mods():
    return jsonify(mod_service.list_available_mods())


@mods_bp.route("/<mod_id>", methods=["GET"])
def get_mod(mod_id):
    info = mod_service.get_mod_info(mod_id)
    if not info:
        return jsonify({"error": "Mod not found"}), 404
    return jsonify({"id": mod_id, **info})
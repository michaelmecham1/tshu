from flask import Blueprint, request, jsonify
from services.server_manager import ServerManager

servers_bp = Blueprint("servers", __name__, url_prefix="/api/servers")

server_manager: ServerManager = None


def init_routes(sm: ServerManager):
    global server_manager
    server_manager = sm


@servers_bp.route("", methods=["GET"])
def list_servers():
    return jsonify(server_manager.list_servers())


@servers_bp.route("", methods=["POST"])
def create_server():
    data = request.get_json()
    if not data or not data.get("name"):
        return jsonify({"error": "Server name is required"}), 400
    try:
        server = server_manager.create_server(data)
        return jsonify(server), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@servers_bp.route("/<server_id>", methods=["GET"])
def get_server(server_id):
    server = server_manager.get_server(server_id)
    if not server:
        return jsonify({"error": "Server not found"}), 404
    return jsonify(server)


@servers_bp.route("/<server_id>", methods=["DELETE"])
def delete_server(server_id):
    remove_data = request.args.get("remove_data", "false").lower() == "true"
    if server_manager.delete_server(server_id, remove_data):
        return jsonify({"message": "Server deleted"}), 200
    return jsonify({"error": "Server not found"}), 404


@servers_bp.route("/<server_id>/start", methods=["POST"])
def start_server(server_id):
    try:
        server = server_manager.start_server(server_id)
        if not server:
            return jsonify({"error": "Server not found"}), 404
        return jsonify(server)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@servers_bp.route("/<server_id>/stop", methods=["POST"])
def stop_server(server_id):
    server = server_manager.stop_server(server_id)
    if not server:
        return jsonify({"error": "Server not found"}), 404
    return jsonify(server)


@servers_bp.route("/<server_id>/restart", methods=["POST"])
def restart_server(server_id):
    server = server_manager.restart_server(server_id)
    if not server:
        return jsonify({"error": "Server not found"}), 404
    return jsonify(server)


@servers_bp.route("/<server_id>/logs", methods=["GET"])
def get_server_logs(server_id):
    tail = request.args.get("tail", 200, type=int)
    logs = server_manager.get_server_logs(server_id, tail)
    if logs is None:
        return jsonify({"error": "Server not found"}), 404
    return jsonify({"logs": logs})


@servers_bp.route("/<server_id>/command", methods=["POST"])
def send_command(server_id):
    data = request.get_json()
    if not data or "command" not in data:
        return jsonify({"error": "Command is required"}), 400
    success = server_manager.send_command(server_id, data["command"])
    if not success:
        return jsonify({"error": "Failed to send command"}), 500
    return jsonify({"message": "Command sent"})


@servers_bp.route("/<server_id>/files", methods=["GET"])
def get_server_files(server_id):
    subpath = request.args.get("path", "")
    result = server_manager.get_server_files(server_id, subpath)
    if result is None:
        return jsonify({"error": "Not found"}), 404
    return jsonify(result)
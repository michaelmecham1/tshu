import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO
from config import DATA_DIR
from services.docker_service import DockerService
from services.server_manager import ServerManager
from services.mod_service import ModService
from routes.servers import servers_bp, init_routes as init_server_routes
from routes.mods import mods_bp, init_routes as init_mod_routes

socketio = SocketIO(cors_allowed_origins="*")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config["SECRET_KEY"] = os.environ.get("TSHU_SECRET_KEY", "change-me")

    CORS(app, origins="*")

    docker_service = DockerService()
    server_manager = ServerManager(DATA_DIR, docker_service)
    mod_service = ModService(DATA_DIR)

    init_server_routes(server_manager)
    init_mod_routes(mod_service)

    app.register_blueprint(servers_bp)
    app.register_blueprint(mods_bp)

    socketio.init_app(app)

    @app.route("/api/health")
    def health():
        return {"status": "ok"}

    frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
    if os.path.exists(frontend_dist):

        @app.route("/", defaults={"path": ""})
        @app.route("/<path:path>")
        def serve_frontend(path):
            if path and os.path.exists(os.path.join(frontend_dist, path)):
                return send_from_directory(frontend_dist, path)
            return send_from_directory(frontend_dist, "index.html")

    @socketio.on("connect")
    def handle_connect():
        pass

    @socketio.on("subscribe_logs")
    def handle_subscribe(data):
        pass

    return app


if __name__ == "__main__":
    app = create_app()
    socketio.run(app, host="0.0.0.0", port=8080, debug=True, allow_unsafe_werkzeug=True)
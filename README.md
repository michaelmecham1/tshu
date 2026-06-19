# TSHU - Terraria Server Hosting Utility

A web-based utility for hosting and managing vanilla and Calamity Mod Terraria servers, all from a Docker-hosted web application.

Built with **Python/Flask** backend and **Vue/TypeScript** frontend.

## Features

- Create and manage multiple Terraria server instances
- Vanilla and Calamity Mod server templates
- Start, stop, restart servers from the web UI
- Server console with command input
- File explorer for world data
- Configurable world size, difficulty, seed, password, max players
- Docker-based server isolation (each server runs in its own container)
- Auto-create worlds on first start

## Quick Start

### Docker Compose (Recommended)

```bash
# Build and start everything
docker compose up --build

# Access the web UI at http://localhost:8080
```

This builds three images:
- **tshu** - The web application (Flask backend + Vue frontend)
- **tshu-terraria-vanilla** - Vanilla Terraria server image (TShock-based)
- **tshu-terraria-calamity** - Calamity Mod Terraria server image (tModLoader-based)

### Development

**Backend:**

```bash
cd backend
python3 -m venv ../.venv
source ../.venv/bin/activate
pip install -r requirements.txt
TSHU_DATA_DIR=./data python app.py
```

**Frontend:**

```bash
cd frontend
npm install
npm run dev     # Dev server at http://localhost:3000 (proxies API to :8080)
npm run build   # Production build to dist/
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/servers` | List all servers |
| POST | `/api/servers` | Create a new server |
| GET | `/api/servers/:id` | Get server details |
| DELETE | `/api/servers/:id` | Delete a server |
| POST | `/api/servers/:id/start` | Start a server |
| POST | `/api/servers/:id/stop` | Stop a server |
| POST | `/api/servers/:id/restart` | Restart a server |
| GET | `/api/servers/:id/logs` | Get server logs |
| POST | `/api/servers/:id/command` | Send console command |
| GET | `/api/servers/:id/files` | Browse server files |
| GET | `/api/mods` | List available mods |

## Configuration

Environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `TSHU_DATA_DIR` | `/data` | Path to store server data |
| `TSHU_SECRET_KEY` | `change-me-in-production` | Flask secret key |
| `TSHU_VANILLA_IMAGE` | `tshu-terraria-vanilla` | Docker image for vanilla servers |
| `TSHU_CALAMITY_IMAGE` | `tshu-terraria-calamity` | Docker image for Calamity servers |
| `TSHU_NETWORK` | `tshu-network` | Docker network name |
| `DOCKER_SOCKET` | `/var/run/docker.sock` | Docker socket path |

## Project Structure

```
tshu/
├── backend/
│   ├── app.py                  # Flask app entry point
│   ├── config.py               # Configuration
│   ├── requirements.txt        # Python dependencies
│   ├── models/
│   │   └── server.py           # Server data model & store
│   ├── routes/
│   │   ├── servers.py          # Server API routes
│   │   └── mods.py             # Mod API routes
│   └── services/
│       ├── docker_service.py   # Docker container management
│       ├── server_manager.py   # Server lifecycle management
│       └── mod_service.py      # Mod management
├── frontend/
│   ├── src/
│   │   ├── api/                # Axios API client
│   │   ├── components/         # Vue components
│   │   ├── router/             # Vue Router
│   │   ├── stores/             # Pinia stores
│   │   ├── types/              # TypeScript types
│   │   └── views/              # Page views
│   └── ...                     # Vue/Vite config
├── terraria-images/
│   ├── vanilla/                # Vanilla Terraria server Docker image
│   │   ├── Dockerfile
│   │   └── entrypoint.sh
│   └── calamity/               # Calamity Mod server Docker image
│       ├── Dockerfile
│       └── entrypoint.sh
├── docker-compose.yml
├── Dockerfile                  # Dev-only (backend)
└── Dockerfile.full             # Production (frontend + backend)
```

## Notes

- The TShock Terraria server binaries must be downloaded during the Docker image build. If the URL changes, update `terraria-images/vanilla/Dockerfile`.
- Calamity Mod `.tmod` files need to be placed in the server's mods volume. The Calamity image uses tModLoader's server mode.
- Each Terraria server runs in its own Docker container with isolated world data volumes.
- Port 7777 is the default Terraria server port; each server maps its port to the host.
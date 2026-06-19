#!/bin/bash
set -e

WORLD_PATH="/root/.local/share/Terraria/Worlds/${WORLD_NAME}.wld"

# Build server config
cat > /server/serverconfig.txt <<EOF
worldname=${WORLD_NAME}
worldsize=${WORLD_SIZE}
difficulty=${DIFFICULTY}
maxplayers=${MAX_PLAYERS}
motd=${MOTD}
port=${PORT}
EOF

if [ -n "$SEED" ]; then
    echo "seed=${SEED}" >> /server/serverconfig.txt
fi

if [ -n "$PASSWORD" ]; then
    echo "password=${PASSWORD}" >> /server/serverconfig.txt
fi

# Auto-create world if it doesn't exist
if [ ! -f "$WORLD_PATH" ]; then
    echo "World not found, creating ${WORLD_NAME}..."
    echo -e "${WORLD_SIZE}\n${WORLD_NAME}\n${DIFFICULTY}\n" | mono /server/TerrariaServer.exe -config /server/serverconfig.txt &
    CREATION_PID=$!
    # Wait for world creation (give it time)
    sleep 30
    kill $CREATION_PID 2>/dev/null || true
fi

exec mono /server/TerrariaServer.exe -config /server/serverconfig.txt
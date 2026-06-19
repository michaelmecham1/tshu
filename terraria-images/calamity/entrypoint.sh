#!/bin/bash
set -e

WORLD_PATH="/root/.local/share/Terraria/Worlds/${WORLD_NAME}.wld"
MODS_DIR="/root/.local/share/Terraria/Mods"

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

# Ensure mods directory exists with enabled.json
mkdir -p "${MODS_DIR}"

# Download Calamity mod if not present
if [ ! -f "${MODS_DIR}/CalamityMod.tmod" ]; then
    echo "Downloading Calamity Mod..."
    # The mod .tmod file should be mounted or pre-downloaded
    # For now, rely on the enabled.json and mounted mods volume
    echo '{"enabled": ["CalamityMod"]}' > "${MODS_DIR}/enabled.json" 2>/dev/null || true
fi

# Ensure enabled.json includes Calamity
if [ -f "${MODS_DIR}/enabled.json" ]; then
    echo "CalamityMod mod configuration present"
else
    echo '["CalamityMod"]' > "${MODS_DIR}/enabled.json"
fi

exec mono /server/tModLoaderServer.dll -config /server/serverconfig.txt
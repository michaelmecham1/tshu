FROM mono:6.12 as base

# Install tModLoader server
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    && rm -rf /var/lib/apt/lists/*

# Download and install tModLoader
RUN mkdir -p /tmodloader \
    && wget -q https://github.com/tModLoader/tModLoader/releases/download/v2024.07/tModLoader.zip -O /tmp/tmod.zip \
    && unzip /tmp/tmod.zip -d /tmodloader \
    && rm /tmp/tmod.zip \
    && chmod +x /tmodloader/tModLoaderServer.dll || true

# Install Steamworks for tModLoader
RUN mkdir -p /tmodloader/Libraries/Native/Linux \
    && wget -q https://github.com/tModLoader/tModLoader/releases/download/v2024.07/tModLoader.server.zip -O /tmp/server.zip \
    && unzip /tmp/server.zip -d /tmodloader \
    && rm /tmp/server.zip || true

FROM mono:6.12-slim

RUN apt-get update && apt-get install -y \
    wget \
    && rm -rf /var/lib/apt/lists/*

COPY --from=base /tmodloader /server

RUN mkdir -p /root/.local/share/Terraria/Worlds /root/.local/share/Terraria/Mods

WORKDIR /server

ENV WORLD_NAME=world
ENV WORLD_SIZE=medium
ENV DIFFICULTY=normal
ENV MAX_PLAYERS=8
ENV MOTD=Welcome!
ENV PORT=7777

COPY terraria-images/calamity/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 7777

ENTRYPOINT ["/entrypoint.sh"]
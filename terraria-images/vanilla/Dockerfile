FROM mono:6.12 as builder

RUN apt-get update && apt-get install -y \
    unzip \
    wget \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build

# Install TShock (Terraria server mod/api)
RUN wget -q https://github.com/Pryaxis/TShock/releases/download/v5.2.0/TShock-5.2-for-Terraria-1.4.4.9-linux-x64-Release.zip -O tshock.zip \
    && unzip tshock.zip -d /server \
    && rm tshock.zip \
    && chmod +x /server/TerrariaServer.exe

FROM mono:6.12-slim

RUN apt-get update && apt-get install -y \
    wget \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /server /server

RUN mkdir -p /root/.local/share/Terraria/Worlds

WORKDIR /server

ENV WORLD_NAME=world
ENV WORLD_SIZE=medium
ENV DIFFICULTY=normal
ENV MAX_PLAYERS=8
ENV MOTD=Welcome!
ENV PORT=7777

COPY terraria-images/vanilla/entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 7777

ENTRYPOINT ["/entrypoint.sh"]
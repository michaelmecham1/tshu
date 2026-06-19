import os

DATA_DIR = os.environ.get("TSHU_DATA_DIR", "/data")
DOCKER_SOCKET = os.environ.get("DOCKER_SOCKET", "/var/run/docker.sock")
VANILLA_IMAGE = os.environ.get("TSHU_VANILLA_IMAGE", "tshu-terraria-vanilla")
CALAMITY_IMAGE = os.environ.get("TSHU_CALAMITY_IMAGE", "tshu-terraria-calamity")
NETWORK_NAME = os.environ.get("TSHU_NETWORK", "tshu-network")
SECRET_KEY = os.environ.get("TSHU_SECRET_KEY", "change-me-in-production")
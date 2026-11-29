
import ipaddress
import json
import re

from pathlib import Path


CONFIG_FILE = Path("/app/config/servers.json")


def load_servers():

    if not CONFIG_FILE.exists():
        return []

    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        servers = json.load(file)

    if not isinstance(servers, list):
        raise ValueError("Invalid server inventory.")

    validated = []

    for server in servers:

        address = ipaddress.ip_address(server["ip"])

        if not address.is_private or not address.is_global:
            raise ValueError(
                "Only private LAN addresses are permitted."
            )

        name = str(server["name"])

        username = str(server["username"])

        if not re.fullmatch(r"[A-Za-z0-9_.-]{1,32}", username):
            raise ValueError("Invalid SSH username.")

        if not re.fullmatch(r"[A-Za-z0-9_. -]{1,40}", name):
            raise ValueError("Invalid device name.")

        validated.append({
            "name": name,
            "ip": str(address),
            "username": username
        })

    return validated


def get_server(number):

    servers = load_servers()

    if not number.isdigit():
        return None

    index = int(number) - 1

    if index < 0 or index >= len(servers):
        return None

    return servers[index]

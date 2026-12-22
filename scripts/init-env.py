"""Create a local .env without overwriting existing credentials."""
from pathlib import Path
import os
import secrets


def main():
    path = Path(__file__).resolve().parents[1] / ".env"
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        print(".env already exists; no changes made.")
        return
    with os.fdopen(fd, "w", encoding="utf-8") as file:
        file.write(f"ZABBIX_DB_PASSWORD={secrets.token_hex(24)}\n")
        file.write(f"GLPI_DB_PASSWORD={secrets.token_hex(24)}\n")
        file.write("GLPI_IMAGE=glpi/glpi:latest\n")
    print("Created .env. Keep it private.")


if __name__ == "__main__":
    main()

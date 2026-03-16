from pathlib import Path

# Get the absolute path of the script file itself
_constants_path = Path(__file__).resolve()

CERTS_PATH = _constants_path.parent.parent / "certs"
SERVER_CRT_PATH = CERTS_PATH / "server.crt"
SERVER_KEY_PATH = CERTS_PATH / "server.key"

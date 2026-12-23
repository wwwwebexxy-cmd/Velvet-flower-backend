"""Run the local Django and Vite servers from the Codex Run action."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

from dotenv import dotenv_values

BACKEND = Path(__file__).resolve().parent.parent
FRONTEND = Path(
    os.environ.get("VELVET_FRONTEND_DIR", str(BACKEND.parent / "Velvet-flower-frontend"))
).resolve()


def main():
    env_file = BACKEND / ".env"
    if not env_file.is_file():
        sys.exit("Create .env from .env.example and enter your new MySQL details first.")
    settings = {**dotenv_values(env_file), **os.environ}
    if not settings.get("DB_NAME") or not settings.get("DB_USER"):
        sys.exit("Set DB_NAME and DB_USER (and DB_PASSWORD if required) in .env first.")
    if not (FRONTEND / "package.json").is_file():
        sys.exit("Frontend not found. Set VELVET_FRONTEND_DIR to its directory.")
    npm = shutil.which("npm.cmd")
    if not npm:
        sys.exit("npm.cmd was not found. Install Node.js and reopen the terminal.")
    if not (FRONTEND / "node_modules").is_dir():
        subprocess.run([npm, "ci"], cwd=FRONTEND, check=True)

    subprocess.run([sys.executable, "manage.py", "migrate"], cwd=BACKEND, check=True)
    frontend_env = {
        **os.environ,
        "VITE_API_BASE_URL": "/backend",
        "VITE_DEV_API_PROXY_TARGET": "http://127.0.0.1:8000",
    }
    processes = []
    try:
        processes.append(subprocess.Popen(
            [sys.executable, "manage.py", "runserver", "127.0.0.1:8000"],
            cwd=BACKEND, creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
        ))
        processes.append(subprocess.Popen(
            [npm, "run", "dev", "--", "--host", "127.0.0.1", "--port", "5173", "--strictPort"],
            cwd=FRONTEND, env=frontend_env,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP,
        ))
        while all(process.poll() is None for process in processes):
            time.sleep(0.5)
        return next((process.returncode for process in processes if process.returncode), 0)
    except KeyboardInterrupt:
        return 0
    finally:
        # Stop only the process trees started by this runner, including reloaders.
        for process in processes:
            if process.poll() is None:
                subprocess.run(
                    ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
                )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        sys.exit(exc.returncode)

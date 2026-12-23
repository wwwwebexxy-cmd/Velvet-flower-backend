# Local development

Create a new MySQL database and a user with access to it. Copy `.env.example`
to `.env` and fill in `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` and
`DB_PORT`. Set `SECRET_KEY` to a new random value. The `.env` file is ignored
by Git.

Keep `Velvet-flower-frontend` next to this repository. In Codex, select the
**Run** action for this project. It installs missing dependencies, applies
Django migrations to the configured database, and starts both servers:

- Storefront: http://127.0.0.1:5173
- Backend: http://127.0.0.1:8000

The runner uses the frontend's local Vite proxy. Press Ctrl+C to stop both
servers. Set `VELVET_FRONTEND_DIR` if the frontend is stored elsewhere.

To run the backend alone on Windows:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 

```
cmd run backend 

.\.venv\Scripts\python.exe manage.py runserver
.\.venv\Scripts\activate.bat
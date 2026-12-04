# AI-Powered Trello Task Management System

Flask task-management application using Supabase PostgreSQL.

## Setup in VS Code (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a `.env` file in this folder (copy `.env.example`) and set `DATABASE_URL` to your Supabase PostgreSQL connection string and `TRELLO_SECRET_KEY` to a private random key. Never commit `.env`. Use the Supabase Session Pooler connection details from the dashboard.

Run the application:

```powershell
python run.py
```

Open `http://127.0.0.1:5000/`. The app creates the PostgreSQL tables automatically on startup. Existing SQLite data is not automatically copied; keep a backup of `instance/trello.db` before any migration.

## Database tables

`users`, `boards`, `board_members`, `tasks`, and `task_history`.

# TaskFlow - Task Management System

IT 120 Final Project (Dockerized Application). A simple Flask web app for creating,
viewing, updating, and deleting tasks (full CRUD).

## Tech Stack
- Python 3.12 / Flask
- Flask-SQLAlchemy (SQLite locally, PostgreSQL in Docker)
- HTML + CSS (Jinja2 templates)

## Features
- Create, view, edit, and delete tasks
- Task fields: title, description, assignee, status, priority, due date
- Search by title and filter by status
- Dashboard counts per status, overdue highlighting

## Software Design Pattern
- **Repository Pattern** (`app/repositories/task_repository.py`): all database operations
  live in `TaskRepository`; the routes never write queries directly.
- **MVC** structure: Model (`app/models.py`), View (`app/templates/`), Controller (`app/routes.py`).

## Project Structure
```
taskflow/
├── app/
│   ├── __init__.py            # app factory + DB setup
│   ├── config.py              # reads environment variables
│   ├── models.py              # Model
│   ├── routes.py              # Controller
│   ├── repositories/
│   │   └── task_repository.py # Repository pattern
│   ├── templates/             # Views
│   └── static/style.css
├── run.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Run Locally (without Docker)
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS/Linux
pip install -r requirements.txt
python run.py
```
Open http://localhost:5000. With no `DATABASE_URL` set, it uses a local SQLite file.

## Environment Variables
Copy `.env.example` to `.env`. Never commit `.env`.

| Variable       | Description                                   |
|----------------|-----------------------------------------------|
| SECRET_KEY     | Flask secret key                              |
| DATABASE_URL   | DB connection string (empty = SQLite)         |
| FLASK_DEBUG    | `1` to enable debug mode                      |

## Docker (Docker Compose: Flask web + PostgreSQL)

### Prerequisites
- Docker Desktop (or Docker Engine) and Docker Compose v2
- Git

### Build and run
```bash
git clone https://github.com/alashroud/Taskflow.git
cd Taskflow
cp .env.example .env        # Windows PowerShell: copy .env.example .env
# edit .env and set SECRET_KEY and POSTGRES_PASSWORD
docker compose up --build -d
```
Open http://localhost:5000

### Architecture
```
Browser -> web container (Flask + Gunicorn, port 5000) -> db container (PostgreSQL 16)
                                                           |
                                                  volume: postgres_data
```

### Useful commands
| Purpose | Command |
|---|---|
| Show services | `docker compose ps` |
| View logs | `docker compose logs -f` |
| Stop (keeps data) | `docker compose down` |
| Stop and DELETE data | `docker compose down -v` |
| Rebuild after code changes | `docker compose up --build -d` |
| Open psql in the database | `docker compose exec db psql -U <POSTGRES_USER> -d <POSTGRES_DB>` |

The web container reaches the database at host `db` (the Compose service name).
Data is stored in the named volume `postgres_data`, so it survives `docker compose down`.

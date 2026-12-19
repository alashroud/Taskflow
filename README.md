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

## Docker
Dockerfile and docker-compose.yml: to be added (Member 4).
The app listens on port 5000 and waits for the database to be ready on startup.

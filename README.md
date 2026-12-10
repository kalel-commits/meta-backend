# Student Management System

A beginner friendly Django and Django REST Framework capstone with MySQL storage and a responsive vanilla JavaScript interface.

## Features

- Staff registration, login, and logout using Django password hashing and session authentication.
- Authenticated student CRUD API and dashboard counts by department.
- Django admin, database migrations, and API tests.
- Responsive browser interface built with HTML, CSS, and `fetch()`.

## Requirements

Python 3.10+, MySQL 8+, and a C compiler/MySQL development headers if `mysqlclient` needs to build on your platform.

## Install and run

1. Create a MySQL database and user (or use an existing local account):

   ```sql
   CREATE DATABASE student_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'student_app'@'localhost' IDENTIFIED BY 'change-this-password';
   GRANT ALL PRIVILEGES ON student_management.* TO 'student_app'@'localhost';
   ```

2. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set `DJANGO_SECRET_KEY`, `DB_USER`, and `DB_PASSWORD` to your values. Keep `.env` private. `DB_NAME` defaults to `student_management`.

4. Apply migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000. Register a staff account in the UI, then log in and manage records. Django's admin is at `/admin/`.

## API reference

All request bodies use JSON. Registration and login are public; student and dashboard endpoints require a logged-in session. Use a browser session for the UI. For Postman, keep cookies between requests: make a GET to `/` first to receive the CSRF cookie, then send that value as `X-CSRFToken` on POST/PUT/DELETE requests along with the session cookie. Session authentication protects state-changing requests from CSRF.

| Method | Path | Purpose |
|---|---|---|
| POST | `/api/auth/register/` | Create `{username,email,password}`; returns 201 |
| POST | `/api/auth/login/` | Authenticate `{username,password}`; returns 200 |
| POST | `/api/auth/logout/` | End current session; returns 200 |
| GET | `/api/dashboard/` | Total count and per-department counts |
| GET, POST | `/api/students/` | List records or create (201) |
| GET, PUT, PATCH, DELETE | `/api/students/<id>/` | Retrieve, update, or delete (204) |

Student fields are `student_id`, `full_name`, `email`, `department`, `year_of_study` (1–4), and `phone_number`. IDs and email addresses are unique. Invalid input returns 400; missing records return 404; unauthenticated API requests return 403 with session authentication.

## Tests

With MySQL available and `.env` configured, run:

```bash
python manage.py test students
```

Tests cover registration/login, CRUD, dashboard JSON, and unauthorized access. For a quick database-independent development setup, you can temporarily set `DATABASES["default"]` to SQLite in `config/settings.py`; the committed default is MySQL as requested.

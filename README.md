# Feedback Board

A simple feedback management system built with FastAPI, SQLAlchemy, SQLite, HTML, and Bootstrap.

## Features

* Submit feedback with title and message
* Store feedback in SQLite database
* View all feedbacks in admin dashboard
* Update feedback status
* Status options:

  * Registered
  * In Review
  * Resolved

## Technologies Used

* FastAPI
* SQLAlchemy
* SQLite
* Jinja2 Templates
* Bootstrap 5

## Project Structure

```text
project/
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── feedback.db
├── README.md
│
├── templates/
│   ├── submit.html
│   └── feedbacks.html
│
└── screenshots/
    ├── submit-page.png
    └── dashboard-page.png
```

## Run Locally

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install fastapi uvicorn sqlalchemy jinja2 python-multipart
```

Run the application:

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

Dashboard:

```text
http://127.0.0.1:8000/feedbacks
```

## Technical Decisions

* FastAPI was selected for its simplicity and high performance.
* SQLAlchemy ORM was used for database operations.
* SQLite was chosen because it is lightweight and sufficient for a small project.
* Bootstrap was used to quickly build a clean and responsive user interface.
* Jinja2 templates were used to connect frontend pages with backend data.

## Screenshots

### Feedback Submission Page

![Submit Page](screenshots/submit-page.png)

### Admin Dashboard

![Dashboard](screenshots/dashboard-page.png)

# Task 9 – FastAPI Schemas and Folder Structure

## Project Overview

A Student Management API developed using FastAPI, SQLAlchemy, Pydantic and SQLite. The project demonstrates modular folder organisation, database models, Pydantic schemas and API routing.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- SQLite

## Project Structure

```text
task 9/
├── app/
│   ├── models/
│   │   ├── __init__.py
│   │   └── student.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── student.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── student.py
│   ├── __init__.py
│   ├── database.py
│   └── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features
- Create student records.
- Retrieve all students.
- Validate input using Pydantic schemas.
- Store student information using SQLite.
- Organise endpoints using APIRouter.

## Running the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/students/` | Create a student |
| GET | `/students/` | Retrieve all students |

## Learning Outcomes
- Understanding SQLAlchemy models.
- Creating Pydantic schemas.
- Organising FastAPI applications into modules.
- Implementing API routers.
- Handling database sessions and dependencies.
- Testing APIs using Swagger UI.
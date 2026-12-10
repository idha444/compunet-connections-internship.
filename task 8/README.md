# Student Result Portal – FastAPI with JWT Authentication

## Project Overview

The Student Result Portal is a backend application developed using FastAPI, MySQL, and SQLAlchemy ORM.

It allows users to manage student information and academic results. JWT authentication is implemented to provide secure access to API endpoints.

## Features

- Register new users.
- Secure password hashing using bcrypt.
- User login and JWT access token generation.
- JWT token verification and expiration.
- Create and retrieve student records.
- Add and retrieve student results.
- Establish a one-to-many relationship between Students and Results.
- Protect API endpoints using authentication.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- Pydantic
- JWT (JSON Web Tokens)
- Passlib and bcrypt
- Uvicorn
- Swagger UI

## Project Structure

```text
task 8/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── .gitignore
└── README.md
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | /register | Register a user |
| POST | /login | Login and generate JWT token |

### Student Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /students | Create a student |
| GET | /students | Retrieve all students |
| GET | /students/{student_id} | Retrieve a student |

### Result Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /results | Add a student result |
| GET | /results | Retrieve all results |
| GET | /students/{student_id}/results | Retrieve results for a student |

All student and result endpoints require JWT authentication.

## Database Relationship

One student can have multiple results.

- Student table stores student details.
- Result table stores subject marks and references the student using a foreign key.

## Running the Project

1. Create and activate a Python virtual environment.
2. Install the required dependencies.
3. Configure database credentials and JWT secret in a local `.env` file.
4. Create the MySQL database.
5. Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

6. Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Security

- Passwords are stored as hashes.
- JWT tokens are used for authentication.
- Protected endpoints reject unauthenticated requests.
- Database credentials and JWT secrets are stored in `.env`.
- `.env` and `.venv` are excluded from Git tracking.

## Learning Outcomes

- Understanding FastAPI authentication.
- Implementing JWT tokens.
- Password hashing and verification.
- SQLAlchemy ORM relationships.
- Building protected REST API endpoints.
- Testing APIs using Swagger UI.
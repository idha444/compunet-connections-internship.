# Compunet Connections Internship

This repository contains the projects, assignments, and practical work completed as part of my internship at **Compunet Connections**.

## Projects

### Client Management System – Nexora Consulting

A web-based client management platform designed to help consultancy businesses manage client registrations, profiles, and service enquiries through a centralized system.

**Technologies Used:** HTML, CSS, JavaScript

**Status:** Frontend Prototype Completed

**Project Folder:** `01-client-management-system`

---

## Internship Tasks

### Task 1 – Python Setup

Set up the Python development environment and explored the essential tools and configurations required for Python programming. This task included Python installation, VS Code setup, and understanding PEP 8 coding standards.

### Task 2 – Python Fundamentals

Explored Python programming fundamentals, including data types, type conversion, mutable and immutable objects, input handling, operators, conditional statements, loops, and comprehensions through practical coding exercises.

### Task 3 – Python Intermediate Concepts

Practised intermediate Python concepts, including data structures, functions, and memory management, through hands-on programming exercises.

### Task 4 – Python OOP Concepts and FastAPI

Learned and implemented Python Object-Oriented Programming concepts and explored FastAPI setup and API development.

**Concepts Covered:**
- Classes and Objects
- Inheritance
- Encapsulation
- Polymorphism
- Abstract Classes
- FastAPI Setup
- GET and POST API Endpoints
- Path and Query Parameters
- Pydantic Models

### Task 5 – FastAPI with MySQL (CRUD Operations)

Developed a REST API using FastAPI and MySQL to perform CRUD operations on employee records.

**Features Implemented:**
- Established a connection between FastAPI and MySQL.
- Retrieved employee records using GET.
- Added new employee records using POST.
- Updated employee details using PUT.
- Deleted employee records using DELETE.
- Used environment variables to manage database credentials securely.

**Technologies Used:** Python, FastAPI, MySQL, Pydantic, mysql-connector-python, python-dotenv

**Concepts Covered:** REST APIs, CRUD Operations, HTTP Methods, Database Connectivity, and Environment Variables.

### Task 6 – FastAPI with ORM and Advanced Python Concepts

Developed a FastAPI application integrated with MySQL using SQLAlchemy ORM. Implemented database operations using ORM models and explored advanced Python concepts through practical coding exercises.

**Features Implemented:**
- Integrated SQLAlchemy ORM with FastAPI and MySQL.
- Created database models using SQLAlchemy.
- Configured database engines, connections, and sessions.
- Implemented Create, Read, Update, and Delete operations using ORM.
- Used FastAPI dependency injection with `Depends()` for database session management.
- Tested API endpoints using Swagger UI.
- Practised creating and applying custom Python decorators.
- Explored generators using `yield` and `next()`.
- Implemented descriptors using `__get__()` and `__set__()`.
- Practised type hints and Python typing concepts.

**Technologies Used:** Python, FastAPI, SQLAlchemy, MySQL, Pydantic, mysql-connector-python, python-dotenv, Uvicorn

**Concepts Covered:** Object Relational Mapping (ORM), Database Sessions, Dependency Injection, CRUD Operations, Decorators, Generators, Descriptors, and Typing.

### Task 7 – FastAPI with ORM (Task Management API)

Developed a simple Task Management API using FastAPI and SQLAlchemy ORM.

**Features Implemented:**
- Created new tasks using POST.
- Retrieved all tasks and individual tasks using GET.
- Updated existing tasks using PUT.
- Deleted tasks using DELETE.
- Managed database sessions using SQLAlchemy.
- Used Pydantic schemas for request validation.
- Handled missing task IDs using HTTP 404 responses.
- Tested API endpoints using Swagger UI.

**Technologies Used:** Python, FastAPI, SQLAlchemy, MySQL, Pydantic, mysql-connector-python, python-dotenv, Uvicorn.

**Concepts Covered:** ORM, Database Models, Sessions, Dependency Injection, CRUD Operations, Pydantic Schemas, HTTP Exception Handling.

### Task 8 – FastAPI Student Result Portal with JWT Authentication

Developed a Student Result Portal using FastAPI, MySQL, and SQLAlchemy ORM, with JWT-based authentication to provide authorised access to API endpoints.

**Features Implemented:**
- Created Student and Result database models.
- Established a one-to-many relationship between students and results.
- Implemented APIs to create and retrieve student records.
- Implemented APIs to create and retrieve examination results.
- Registered users with securely hashed passwords using bcrypt.
- Implemented user login and JWT access token generation.
- Protected student and result endpoints using JWT authentication.
- Tested authenticated and unauthenticated API requests using Swagger UI.

**Technologies Used:** Python, FastAPI, SQLAlchemy, MySQL, Pydantic, JWT, Passlib, bcrypt, python-jose, python-dotenv, Uvicorn.

**Concepts Covered:** ORM Relationships, One-to-Many Relationships, Password Hashing, JWT Authentication, Token Verification, API Authorisation, and Dependency Injection.

### Task 9 – FastAPI Schemas and Folder Structure

Developed a Student Management API using FastAPI, SQLAlchemy ORM, Pydantic schemas, and SQLite. Organised the application into separate modules to maintain a clean and structured project architecture.

**Features Implemented:**
- Created a modular project structure with separate folders for models, schemas, and routers.
- Configured SQLite database connectivity using SQLAlchemy.
- Created a Student database model.
- Implemented Pydantic schemas for student creation and response validation.
- Created a POST endpoint to add student records.
- Created a GET endpoint to retrieve all student records.
- Used dependency injection with `Depends()` for database session management.
- Implemented response validation using `response_model`.
- Tested API endpoints and request validation using Swagger UI.

**Technologies Used:** Python, FastAPI, SQLAlchemy, SQLite, Pydantic, Uvicorn.

**Concepts Covered:** Modular Project Structure, ORM Models, Pydantic Schemas, Request and Response Validation, Database Sessions, Dependency Injection, and REST API Development.

### Task 10 – FastAPI Relationships (To-Do Management API)

Developed a To-Do Management API using FastAPI, SQLAlchemy ORM, and SQLite to understand database relationships and implement CRUD operations. Established a one-to-many relationship between Users and Tasks, allowing a user to manage multiple tasks.

**Features Implemented:**
- Created separate User and Task database models.
- Established a one-to-many relationship between Users and Tasks using SQLAlchemy.
- Implemented foreign key relationships between database tables.
- Created APIs to register users and retrieve user records.
- Implemented task creation, retrieval, updating, and deletion operations.
- Retrieved all tasks associated with a particular user using `user.tasks`.
- Retrieved the user associated with a particular task using `task.user`.
- Implemented error handling for invalid user and task IDs.
- Organised the application using separate models, schemas, and routers.
- Tested API endpoints and database relationships using Swagger UI.

**Technologies Used:** Python, FastAPI, SQLAlchemy, SQLite, Pydantic, Uvicorn.

**Concepts Covered:** SQLAlchemy ORM Relationships, One-to-Many Relationships, Foreign Keys, Relationship Attributes, CRUD Operations, Pydantic Schemas, Modular Project Structure, and Dependency Injection.

---

## Repository Structure

```text
compunet-connections-internship/
│
├── README.md
├── .gitignore
├── index.html
│
├── 01-client-management-system/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── enquiry.html
│   ├── css/
│   └── js/
│
├── task1.py
├── task2.py
├── task3.py
│
├── task 4/
│   ├── abstractclass.py
│   ├── class, inheritance.py
│   ├── encapsulation.py
│   ├── polymorphism.py
│   └── fastapi_practice/
│       └── main.py
│
├── task 5/
│   └── main.py
│
├── task 6/
│   ├── database.py
│   ├── models.py
│   ├── main.py
│   ├── test_orm.py
│   ├── decorators.py
│   ├── generators.py
│   ├── descriptors.py
│   └── typing_practice.py
│
├── task 7/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── task 8/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── .gitignore
│   └── README.md
│
├── task 9/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── student.py
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   └── student.py
│   │   └── schemas/
│   │       ├── __init__.py
│   │       └── student.py
│   ├── .gitignore
│   ├── README.md
│   └── requirements.txt
│
├── task 10/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   └── schemas/
│   │       ├── __init__.py
│   │       ├── user.py
│   │       └── task.py
│   ├── .gitignore
│   ├── README.md
│   └── requirements.txt
│
└── More projects and assignments will be added as the internship progresses.
```

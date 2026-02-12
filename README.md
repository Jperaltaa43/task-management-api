# Task Management API

A RESTful Task Management API built with FastAPI and SQLAlchemy.

This project demonstrates backend development fundamentals including relational modeling, business rules enforcement, and structured API design.

---

## Features

- User management
- Project management
- Task management
- State transitions with business rules
- Relational queries (project-scoped tasks)

---

## Business Logic

- A task must belong to a project
- A task cannot be marked as `done` unless it is assigned to a user
- Tasks are retrievable by project

---

## Tech Stack

- Python 3.12
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

---

## Project Structure

```
app/
├── main.py
├── database.py
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── schemas/
│   ├── __init__.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── routers/
│   ├── __init__.py
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
└── core/
    ├── __init__.py
    └── enums.py
```

---

## API Endpoints

### Users
- `POST /users`
- `GET /users`
- `GET /users/{id}`

### Projects
- `POST /projects`
- `GET /projects`
- `GET /projects/{id}`
- `GET /projects/{id}/tasks`

### Tasks
- `POST /tasks`
- `GET /tasks`
- `GET /tasks/{id}`
- `PATCH /tasks/{id}/status`

---

### Purpose


This project demonstrates practical backend engineering skills, including relational data modeling, business rule enforcement, RESTful API design, and structured application architecture.

It reflects production-oriented development practices suitable for backend internship and junior engineering positions.


---

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/Jperaltaa43/task-management-api.git 
   cd TASK_MANAGEMENT_API
   ```

2. Create a virtual environment:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run the server:
   ```
   uvicorn app.main:app --reload
   ```

---

## API Documentation

Interactive API documentation is available at:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

---

## Database

SQLite is used for development. The database file is automatically created at:

```
task_management.db
```

---

## Example Request

Create a task:

POST /tasks

{
  "title": "Implement authentication",
  "description": "Add JWT-based login",
  "project_id": 1,
  "assigned_user_id": 2
}


## Business Rules

- A task must belong to a project
- A task cannot be marked as `done` unless it is assigned to a user
- Tasks are retrievable by project

---

## License

MIT

## Author

Jesus Ivan Peralta
Computer Systems Engineering Student  
Expected Graduation: May 2027
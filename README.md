
# FDE W01 - Employee Management API

## Project Overview

A REST API built using Python and FastAPI for managing
employee records.

This project demonstrates:

- REST API development
- Pydantic request and response validation
- SQLite database persistence
- SQLAlchemy ORM
- Alembic database migrations
- Automated testing with Pytest
- Structured logging and basic audit events
- Environment-based configuration
- Git version control

## Technology Stack

- Python 3.12
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Alembic
- Pytest
- uv

## Project Structure

```text
app/
├── main.py
├── api/
│   └── employee_routes.py
├── models/
│   └── employee.py
├── schemas/
│   └── employee_schema.py
├── services/
│   └── employee_services.py
├── database/
│   └── connection.py
└── core/
    ├── config.py
    └── logging_config.py

tests/
├── conftest.py
└── test_employee.py

migrations/
├── env.py
└── versions/
```

## Installation

Clone the repository:

```powershell
git clone https://github.com/prem-bv/app_fde.git
cd app_fde
```

Install dependencies:

```powershell
uv sync
```

## Environment Configuration

Create a `.env` file in the project root.

Copy the contents of `.env.example`.

Example:

```dotenv
DATABASE_URL=sqlite:///./employee_management.db
APP_NAME=Employee Management API
DEBUG=false
```

## Database Setup

Apply Alembic migrations:

```powershell
uv run alembic upgrade head
```

This creates the database tables.

## Run Application

```powershell
uv run uvicorn app.main:app --reload
```

## Swagger Documentation

Open:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint                     | Description             |
| ------ | ---------------------------- | ----------------------- |
| GET    | `/`                        | Application welcome     |
| POST   | `/employees`               | Create employee         |
| GET    | `/employees`               | Retrieve all employees  |
| GET    | `/employees/{employee_id}` | Retrieve employee by ID |
| PUT    | `/employees/{employee_id}` | Update employee         |
| DELETE | `/employees/{employee_id}` | Delete employee         |

## Validation and Error Handling

- Invalid request data: HTTP 422
- Employee not found: HTTP 404
- Duplicate employee email: HTTP 409
- Successful creation: HTTP 201
- Successful deletion: HTTP 204

## Automated Testing

Run:

```powershell
uv run python -m pytest tests/test_employee.py -v
```

The project includes eight automated tests covering
employee CRUD and validation scenarios.

Tests use an isolated in-memory SQLite database.

## Logging

The application produces structured JSON logs for
employee creation, updates and deletions.

Logs include:

- Timestamp
- Log level
- Operation message
- Logger name

These demonstrate basic audit events, not a
production-grade audit system.

## Known Limitations

- SQLite is used for local lab development.
- Authentication and authorization are not implemented.
- Audit logs are not stored in tamper-resistant storage.
- No production deployment is configured.

## Future Improvements

- PostgreSQL integration
- Authentication and authorization
- Persistent audit storage
- API pagination
- CI/CD pipeline

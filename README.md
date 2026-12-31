
# FDE W01 - Employee Management API

## 1. Project Overview

A RESTful Employee Management API developed using Python and FastAPI as part of the FDE Phase 1, Week 01 practical learning programme.

The application demonstrates enterprise backend development concepts, including:

- REST API development using FastAPI
- Request and response validation using Pydantic
- Employee CRUD operations
- PostgreSQL database persistence
- SQLAlchemy ORM
- Alembic database migrations
- Automated API testing using Pytest
- Isolated SQLite database for automated testing
- Structured JSON logging
- Basic audit-event logging
- Environment-based configuration
- Git and GitHub version control
- Layered application architecture

The application currently focuses on backend functionality. Frontend development and Microsoft Entra ID authentication are planned as future enhancements.

---

## 2. Technology Stack

| Technology    | Purpose                            |
| ------------- | ---------------------------------- |
| Python 3.12   | Backend programming language       |
| FastAPI       | REST API framework                 |
| Pydantic      | Request and response validation    |
| PostgreSQL 16 | Application database               |
| Psycopg 3     | PostgreSQL database driver         |
| SQLAlchemy    | Object Relational Mapping          |
| Alembic       | Database migrations                |
| SQLite        | Isolated automated test database   |
| Pytest        | Automated testing                  |
| HTTPX         | HTTP testing support               |
| uv            | Python dependency management       |
| Git           | Version control                    |
| GitHub        | Source code repository             |
| VS Code       | Development environment            |
| pgAdmin 4     | PostgreSQL database administration |

---

## 3. Application Architecture

The application follows a Layered Architecture with a Service Layer pattern.

### Architecture Layers

| Layer               | Responsibility                       |
| ------------------- | ------------------------------------ |
| API Layer           | Receives and processes HTTP requests |
| Schema Layer        | Validates request and response data  |
| Service Layer       | Implements application operations    |
| Model Layer         | Defines database entities            |
| Database Layer      | Manages database connections         |
| Configuration Layer | Manages environment settings         |
| Logging Layer       | Records application events           |

### Request Processing Flow

1. Client sends an HTTP request.
2. FastAPI identifies the appropriate endpoint.
3. Pydantic validates incoming data.
4. API router calls the service layer.
5. Service layer performs database operations.
6. SQLAlchemy communicates with PostgreSQL.
7. PostgreSQL stores or retrieves employee information.
8. FastAPI returns a structured JSON response.

---

## 4. Project Structure

```text
app_fde/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   └── employee_routes.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── employee.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── employee_schema.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── employee_services.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── connection.py
│   │
│   └── core/
│       ├── __init__.py
│       ├── config.py
│       └── logging_config.py
│
├── tests/
│   ├── conftest.py
│   └── test_employee.py
│
├── migrations/
│   ├── env.py
│   └── versions/
│
├── docs/
│   └── W01/
│       ├── technical-decisions.md
│       ├── test-evidence.md
│       ├── learning-gaps.md
│       └── screenshots/
│
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 5. Prerequisites

Ensure the following software is installed:

- Python 3.12 or compatible version
- uv package manager
- PostgreSQL 16
- pgAdmin 4
- Git
- VS Code

Verify:

```powershell
python --version
uv --version
git --version
```

---

## 6. Installation

### Step 1: Clone the Repository

```powershell
git clone https://github.com/prem-bv/app_fde.git
```

Navigate to the project:

```powershell
cd app_fde
```

### Step 2: Install Dependencies

```powershell
uv sync
```

This installs the required dependencies into the project's virtual environment.

No manual virtual environment activation is required when using `uv run`.

---

## 7. PostgreSQL Database Configuration

The application uses a local PostgreSQL 16 database.

### Local Development Configuration

| Setting                | Value               |
| ---------------------- | ------------------- |
| Host                   | 127.0.0.1           |
| Port                   | 5433                |
| Database               | employee_management |
| Application User       | employee_app        |
| Database Administrator | fde_dev             |

The PostgreSQL server runs locally on port 5433.

The application connects using the dedicated `employee_app` account rather than the PostgreSQL administrator.

### Create the Database

Using pgAdmin 4 or psql, connect with an authorized database administrator.

Execute:

```sql
CREATE DATABASE employee_management;
```

Create a dedicated application user if one does not already exist.

Grant the necessary database and schema permissions.

For local development, the application user requires permission to connect and access the application tables.

If Alembic migrations run using the application account, that account also requires appropriate schema creation privileges.

---

## 8. Environment Configuration

Create a `.env` file in the project root.

Example:

```dotenv
DATABASE_URL=postgresql+psycopg://employee_app:YOUR_PASSWORD@127.0.0.1:5433/employee_management
APP_NAME=Employee Management API
DEBUG=false
```

Replace `YOUR_PASSWORD` with your local PostgreSQL application password.

If the password contains reserved URL characters, encode them appropriately.

### Security Guidelines

- Never commit `.env` to GitHub.
- Never hardcode database credentials in Python source files.
- Use `.env.example` to document configuration requirements.
- Use a dedicated database account with limited permissions.
- Use approved secret management for production environments.

---

## 9. Database Migrations

Alembic manages database schema changes.

### Apply Migrations

From the project root:

```powershell
uv run alembic upgrade head
```

This applies the existing migrations to PostgreSQL.

### Check Migration Status

```powershell
uv run alembic current
```

### Verify Tables in pgAdmin 4

Navigate to:

Servers → FDE Local PostgreSQL → Databases → employee_management → Schemas → public → Tables

Expected tables:

```text
employees
alembic_version
```

The `employees` table stores employee information.

The `alembic_version` table tracks the applied migration revision.

---

## 10. Run the Application

From the project root:

```powershell
uv run uvicorn app.main:app --reload
```

Expected server address:

http://127.0.0.1:8000

The `--reload` option is intended for local development.

### Swagger API Documentation

Open:

http://127.0.0.1:8000/docs

Swagger UI allows interactive testing of the API endpoints.

---

## 11. Employee API Endpoints

| Method | Endpoint                     | Description                 |
| ------ | ---------------------------- | --------------------------- |
| GET    | `/`                        | Application welcome message |
| POST   | `/employees`               | Create employee             |
| GET    | `/employees`               | Retrieve all employees      |
| GET    | `/employees/{employee_id}` | Retrieve employee by ID     |
| PUT    | `/employees/{employee_id}` | Update employee information |
| DELETE | `/employees/{employee_id}` | Delete employee             |

### Example: Create Employee

Request:

```http
POST /employees
```

Request body:

```json
{
    "name": "Test Employee",
    "email": "test.employee@example.com",
    "department": "IT",
    "salary": 50000
}
```

Expected successful response:

HTTP 201 Created

```json
{
    "id": 1,
    "name": "Test Employee",
    "email": "test.employee@example.com",
    "department": "IT",
    "salary": 50000
}
```

The actual ID depends on existing database records.

---

## 12. Data Validation

Pydantic validates incoming employee information.

### Validation Rules

| Field      | Validation                |
| ---------- | ------------------------- |
| name       | String, 2–100 characters |
| email      | Valid email format        |
| department | String                    |
| salary     | Number greater than zero  |

Invalid requests return HTTP 422.

Duplicate employee emails return HTTP 409.

---

## 13. Error Handling

The application implements basic structured HTTP error handling.

| HTTP Status | Meaning                   |
| ----------- | ------------------------- |
| 200         | Successful request        |
| 201         | Employee created          |
| 204         | Employee deleted          |
| 404         | Employee not found        |
| 409         | Duplicate email conflict  |
| 422         | Request validation failed |
| 500         | Unexpected server error   |

Database integrity failures are handled using SQLAlchemy exceptions and transaction rollback.

---

## 14. Automated Testing

The project uses Pytest and FastAPI TestClient.

### Run Tests

```powershell
uv run python -m pytest tests/test_employee.py -v
```

### Test Coverage

| Test Case               | Expected Result |
| ----------------------- | --------------- |
| Home endpoint           | HTTP 200        |
| Create employee         | HTTP 201        |
| Retrieve all employees  | HTTP 200        |
| Retrieve employee by ID | HTTP 200        |
| Update employee         | HTTP 200        |
| Delete employee         | HTTP 204        |
| Duplicate email         | HTTP 409        |
| Invalid salary          | HTTP 422        |

### Latest Verified Test Result

```text
8 passed
```

### Test Isolation

Automated tests use an isolated in-memory SQLite database.

Each test receives a fresh database through Pytest fixtures and FastAPI dependency overrides.

This prevents automated tests from modifying PostgreSQL development records.

Note: PostgreSQL-specific automated integration tests are not yet implemented.

---

## 15. Structured Logging and Audit Events

The application uses Python logging with JSON formatting.

### Logged Operations

- Employee creation
- Employee update
- Employee deletion

### Example Log

```json
{
    "timestamp": "2026-12-28T10:30:00+00:00",
    "level": "INFO",
    "message": "AUDIT: Employee created successfully: employee_id=1",
    "logger": "employee_api"
}
```

The timestamp and employee ID are illustrative.

### Current Limitations

The implementation demonstrates basic audit-event logging.

It does not yet provide:

- Authenticated actor identification
- Persistent audit storage
- Tamper-resistant audit records
- Request correlation IDs
- Audit retention policies

---

## 16. Debugging

The application supports debugging through VS Code and Python Debugger.

### Debugging Capabilities

- Breakpoints
- Step Into
- Step Over
- Step Out
- Variable inspection
- Debug Console
- Exception investigation

Common issues resolved during development include:

- Python module import errors
- Incorrect working directories
- Python indentation errors
- Recursive function calls
- Pytest assertion failures
- PostgreSQL connection and authentication errors

---

## 17. Technical Decisions and Evidence

W01 assessment documentation is available under:

```text
docs/W01/
```

### Technical Decisions

docs/W01/technical-decisions.md

### Automated Test Evidence

docs/W01/test-evidence.md

### Learning Gaps and Remediation

docs/W01/learning-gaps.md

These documents describe the implementation decisions, test results, challenges and learning outcomes.

---

## 18. Security Considerations

The current application includes:

- Pydantic request validation
- Database uniqueness constraints
- Database transaction rollback
- Environment-based configuration
- Dedicated PostgreSQL application user
- Basic structured audit events

### Security Features Planned

- Microsoft Entra ID Single Sign-On
- OAuth 2.0 / OpenID Connect integration
- JWT access-token validation
- Role-based access control
- HTTPS deployment
- API rate limiting
- Secure audit storage
- Automated security testing

The current application should not be considered production-ready.

---

## 19. Known Limitations

- PostgreSQL currently runs as a local development instance.
- The local database requires manual startup.
- Authentication and authorization are not implemented.
- Employee APIs are not yet protected by identity-based access controls.
- Automated tests use SQLite rather than PostgreSQL.
- Audit events are not stored in tamper-resistant storage.
- API pagination is not implemented.
- No production deployment is configured.

---

## 20. Future Improvements

Planned enhancements include:

1. React and TypeScript frontend
2. Microsoft Entra ID Single Sign-On
3. Role-based authorization
4. PostgreSQL integration testing
5. Persistent audit logging
6. API pagination and filtering
7. CI/CD using GitHub Actions
8. Docker containerization
9. Secure deployment and monitoring

---

## 21. Project Repository

GitHub Repository:

https://github.com/prem-bv/app_fde

This repository contains the FDE W01 Employee Management API implementation, documentation, automated tests and database migrations.

---

## 22. Conclusion

The FDE W01 Employee Management API demonstrates practical backend engineering concepts using Python, FastAPI, Pydantic, SQLAlchemy, PostgreSQL and Alembic.

The application supports employee CRUD operations, request validation, structured error handling, automated testing, logging and environment-based configuration.

The project provides a foundation for future enterprise capabilities, including frontend development, Microsoft Entra ID authentication, role-based authorization and AI-powered employee services.

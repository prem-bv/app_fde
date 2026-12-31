# W01 - Technical Decisions

## 1. Application Framework

Decision: FastAPI

Reason:
FastAPI supports REST API development, Pydantic
validation and automatic OpenAPI documentation.

## 2. Database Selection and Migration

### Initial Decision: SQLite

SQLite was initially selected because PostgreSQL
administrator credentials were unavailable.

SQLite allowed development without administrator
permissions or a separate database server.

### Updated Decision: PostgreSQL 16

The application was migrated to PostgreSQL 16
after creating a separate local database cluster.

### PostgreSQL Configuration

- Host: 127.0.0.1
- Port: 5433
- Database: employee_management
- Application User: employee_app
- Administrator: fde_dev

### Reason for Migration

- Better alignment with enterprise database practices.
- Supports concurrent database operations.
- Provides role-based database permissions.
- Supports future application expansion.

### Implementation

- Psycopg 3 provides PostgreSQL connectivity.
- SQLAlchemy manages database operations.
- Alembic creates and updates database tables.
- Pydantic Settings loads database configuration.

### Testing Strategy

- PostgreSQL is used for application development.
- SQLite remains the isolated automated test database.
- Eight automated Pytest tests passed.
- CRUD operations were verified through Swagger
  and pgAdmin 4.

### Trade-offs

- PostgreSQL requires a running database server.
- Database credentials must be managed securely.
- SQLite tests do not fully verify PostgreSQL-specific behavior.

### Future Improvement

Add PostgreSQL integration tests and automated
database startup for local developmen

Decision: SQLite

Reason:
PostgreSQL 16 was installed locally, but administrator
credentials and permissions were unavailable.

Alternative:
PostgreSQL

Trade-off:
SQLite simplifies local development but is less suitable
for high-concurrency enterprise workloads.

## 3. ORM

Decision: SQLAlchemy

Reason:
Provides Python-based database models and operations,
reducing the need to write SQL for every CRUD operation.

## 4. Database Migrations

Decision: Alembic

Reason:
Tracks schema changes and allows the database
structure to be recreated in another environment.

## 5. Automated Testing

Decision: Pytest with FastAPI TestClient

Reason:
Automates API verification and regression testing.

Test isolation:
An in-memory SQLite database is created separately
for each test.

## 6. Configuration

Decision: Pydantic Settings and .env

Reason:
Separates environment-specific configuration
from application code.

Security:
.env is excluded from Git.

## 7. Logging

Decision: Python logging with JSON formatting

Reason:
Provides structured logs for employee create,
update and delete operations.

Limitation:
Current logs demonstrate basic audit events,
not tamper-resistant production auditing.


# W01 - Technical Decisions

## 1. Application Framework

Decision: FastAPI

Reason:
FastAPI supports REST API development, Pydantic
validation and automatic OpenAPI documentation.

## 2. Database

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

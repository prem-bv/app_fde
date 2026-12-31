# FDE W01 - Automated Test Evidence

## 1. Project Information

Project: Employee Management API
Framework: FastAPI
Database: SQLite
Testing Framework: Pytest
Python Version: 3.12.10

## 2. Test Execution

Command:

```powershell
uv run python -m pytest tests/test_employee.py -v
```

## 3. Test Results

| Test Case          | Expected Result | Status |
| ------------------ | --------------- | ------ |
| Home endpoint      | HTTP 200        | PASS   |
| Create employee    | HTTP 201        | PASS   |
| Get all employees  | HTTP 200        | PASS   |
| Get employee by ID | HTTP 200        | PASS   |
| Update employee    | HTTP 200        | PASS   |
| Delete employee    | HTTP 204        | PASS   |
| Duplicate email    | HTTP 409        | PASS   |
| Invalid salary     | HTTP 422        | PASS   |

## 4. Execution Summary

Total Tests: 8
Passed: 8
Failed: 0

## 5. Test Isolation

Automated tests use an isolated in-memory SQLite
database configured through`uv pip install azure-ai-projects azure-ai-inference azure-identity openai langchain langgraph langchain-openai qdrant-client sentence-transformers mcp langfuse ragas`

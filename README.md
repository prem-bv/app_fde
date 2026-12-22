
# FDE W01 - Employee Management API

## Overview

A Python FastAPI application demonstrating REST API
development, Pydantic validation, debugging and Git.

## Technologies

- Python
- FastAPI
- Pydantic
- uv
- Git

## Installation

Clone the repository:

git clone https://github.com/prem-bv/app_fde.git

Navigate to the project:

cd app_fde

Install dependencies:

uv sync

## Run Application

uv run uvicorn app.main:app --reload

## API Documentation

http://127.0.0.1:8000/docs

## Endpoints

GET / - Application welcome message

POST /employees - Validate and receive employee information

## Testing

Use Swagger UI to submit employee data.

## Note

Employee information is currently validated and returned.
Database persistence is not implemented.

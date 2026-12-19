# FastAPI Calculator

A FastAPI backend service supporting user registration and login, BREAD operations (Browse, Read, Edit, Add, Delete) for calculations backed by PostgreSQL, automated integration testing with `pytest`, and CI/CD deployment to Docker Hub via GitHub Actions.

## Features

- **User Authentication**
  - `POST /users/register` — Register a new user account (`201 Created`)
  - `POST /users/login` — Authenticate an existing user (`200 OK`)
- **Calculations (BREAD)**
  - `GET /calculations` — Browse all calculations
  - `GET /calculations/{id}` — Read a single calculation by ID
  - `POST /calculations` — Add a new calculation (`201 Created`)
  - `PUT /calculations/{id}` / `PATCH /calculations/{id}` — Edit an existing calculation
  - `DELETE /calculations/{id}` — Delete a calculation
- **Legacy Compatibility Routes**
  - `GET /` — Service root / health check
  - `POST /calculate` — Direct calculation endpoint
- **Interactive API Docs**
  - Swagger UI available at `/docs`

## Project Structure

- `main.py` — FastAPI application entry point and legacy routes
- `database.py` — SQLAlchemy engine, session management, and DB dependency
- `models.py` — SQLAlchemy ORM models
- `schemas.py` — Pydantic request/response schemas
- `calculation_factory.py` — Factory logic for calculation operations
- `routers/users.py` — User registration and login routes
- `routers/calculations.py` — Calculation BREAD routes
- `tests/` — Unit and API integration tests (`test_api_integration.py`, etc.)

## Local Setup

### 1. Start PostgreSQL

Run a local PostgreSQL container on port `5433` matching the test configuration:

```powershell
docker run --name fastapi-pg -e POSTGRES_USER=app -e POSTGRES_PASSWORD=app -e POSTGRES_DB=app_test -p 5433:5432 -d postgres:16

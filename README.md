# FastAPI Calculator (JWT Auth, Front-End & CI/CD)

A FastAPI backend and HTML/JS front-end featuring JWT-based user registration and login, PostgreSQL/SQLAlchemy persistence, Playwright end-to-end (E2E) tests, and an automated GitHub Actions CI/CD pipeline that builds and pushes the Docker image to Docker Hub.

## Links

- **GitHub Repository:** https://github.com/dp0808-ui/fastapi-calculator
- **Docker Hub Repository:** https://hub.docker.com/r/dp2268/fastapi-calculator2

## Project Structure

- `main.py` — FastAPI app setup, router registration, `/static` mount, and `/register` + `/login` HTML routes
- `routers/users.py` — `/register` and `/login` authentication endpoints (plus `/users/*` compatibility routes)
- `auth.py` — `bcrypt` password hashing and `PyJWT` token creation/verification
- `schemas.py` — Pydantic request/response schemas (including auth and token schemas)
- `models.py` — SQLAlchemy models (`User` with `password_hash`, `username`, `email`, etc.)
- `database.py` — SQLAlchemy engine and `get_db` dependency
- `static/register.html` — Registration form and client-side validation
- `static/login.html` — Login form and client-side validation
- `tests/test_e2e_auth.py` — Playwright E2E tests for registration and login flows
- `.github/workflows/ci-cd.yml` — GitHub Actions CI/CD pipeline (`test` + `deploy` to Docker Hub)

## Running the Application & Front-End

### Option 1: Run Locally with Uvicorn

1. Install dependencies:
   ```powershell
   python -m pip install -r requirements.txt

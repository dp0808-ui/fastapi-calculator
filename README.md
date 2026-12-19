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
   ```
2. Set environment variables and start the server:
   ```powershell
   $env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/fastapi_calc"
   $env:JWT_SECRET_KEY="replace-with-a-strong-secret"
   python -m uvicorn main:app --reload --port 8000
   ```
3. Open the front-end pages in your browser:
   - Registration: `http://127.0.0.1:8000/register`
   - Login: `http://127.0.0.1:8000/login`
   - API docs: `http://127.0.0.1:8000/docs`

### Option 2: Pull & Run from Docker Hub

```powershell
docker pull dp2268/fastapi-calculator2:latest
docker run --rm -p 8000:8000 `
  -e DATABASE_URL="postgresql+psycopg://postgres:postgres@host.docker.internal:5432/fastapi_calc" `
  -e JWT_SECRET_KEY="replace-with-a-strong-secret" `
  dp2268/fastapi-calculator2:latest
```

## Running Tests (Unit, Integration & Playwright E2E)

### Unit & Integration Tests

```powershell
python -m pytest -v --ignore=tests/test_e2e.py --ignore=tests/test_e2e_auth.py
```

### Playwright E2E Auth Tests

1. Install Playwright and Chromium (first time only):
   ```powershell
   python -m pip install playwright
   python -m playwright install chromium
   ```
2. With PostgreSQL running and `DATABASE_URL` configured, start Uvicorn on `http://127.0.0.1:8000` in one terminal, then run:
   ```powershell
   python -m pytest -v tests/test_e2e_auth.py
   ```

## CI/CD Pipeline

On pushes to `main`, `.github/workflows/ci-cd.yml` runs:
1. **`test` job:** Spins up PostgreSQL, installs Python dependencies and Playwright Chromium, runs `pytest` on unit/integration tests, starts Uvicorn, and executes `tests/test_e2e_auth.py`.
2. **`deploy` job:** Builds the Docker image and pushes it to `dp2268/fastapi-calculator2` after `test` passes.

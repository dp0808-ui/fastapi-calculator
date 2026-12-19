# FastAPI Calculator

FastAPI project extended with SQLAlchemy database models (`User` and `Calculation`), Pydantic validation schemas, password hashing utilities, a calculation factory, unit and PostgreSQL integration tests, and a GitHub Actions CI/CD pipeline that deploys to Docker Hub.

## Project Structure

- `models.py`: SQLAlchemy `User` and `Calculation` models (with unique constraints, foreign keys, and timestamps).
- `schemas.py`: Pydantic schemas (`UserCreate`, `UserRead`, `CalculationCreate`, `CalculationRead`).
- `security.py`: Password hashing and verification helpers.
- `calculation_factory.py`: Calculation types and factory for `Add`, `Sub`, `Multiply`, and `Divide`.
- `tests/`: Unit and integration test suites (`test_user_unit.py`, `test_user_integration.py`, `test_calculation_unit.py`, `test_calculation_integration.py`).
- `.github/workflows/ci-cd.yml`: GitHub Actions workflow running tests against PostgreSQL and pushing the Docker image on success.

## Running Tests Locally

Make sure dependencies are installed, then run the unit and integration tests (ignoring the Playwright E2E suite if not configured locally):

```bash
PYTHONPATH=. python -m pytest -v

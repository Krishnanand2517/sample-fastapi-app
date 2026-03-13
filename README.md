# Sample FastAPI App

A small example project demonstrating a **modern Python web backend** using:

* FastAPI
* uv (dependency management)
* Ruff (linting + formatting)
* Pyright (type checking)
* pytest (testing)


# Project Setup

Install dependencies:

```
uv sync
```


# Running the Server

Start the development server:

```
uv run uvicorn sample_fastapi_app.main:app --reload --app-dir src
```

API docs will be available at:

```
http://127.0.0.1:8000/docs
```


# Running Tests

```
uv run pytest
```


# Linting

Check code quality:

```
uv run ruff check .
```


# Formatting Code

Format the project:

```
uv run ruff format .
```


# Type Checking

Run static type checking:

```
uv run pyright
```


# Project Structure

```
src/
  sample_fastapi_app/
    main.py
    api/
      todo_routes.py
    models.py
    schemas.py
    service.py

tests/
  test_sample.py
```

* `api/`: API route definitions
* `schemas.py`: Pydantic models
* `models.py`: Internal data models
* `service.py`: business logic
* `tests/`: pytest test suite

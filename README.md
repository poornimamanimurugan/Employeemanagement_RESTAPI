# Employee Management REST API

A small FastAPI + SQLite REST API for managing employee records, protected by an API key.

## Features
- Create, list, get, update, and delete employees
- Request/response validation with Pydantic
- SQLite persistence (`employees.db`)
- API key authentication via `X-API-Key` header

## Requirements
- Python 3.10+

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration
Set a secret API key (required; the server refuses requests if it is missing):

```bash
export API_KEY="your-secret-key"
```

You can also place it in a local `.env` file (not committed):
```
API_KEY=your-secret-key
```

## Run
```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

## Endpoints
| Method | Endpoint | Description |
|---|---|---|
| POST | `/employees/` | Create an employee |
| GET | `/employees/` | List employees |
| GET | `/employees/{id}` | Get an employee |
| PUT | `/employees/{id}` | Update an employee |
| DELETE | `/employees/{id}` | Delete an employee |

All `/employees/*` endpoints require the header:
```
X-API-Key: <your-secret-key>
```

## Tests
```bash
pytest
```

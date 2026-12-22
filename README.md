# Expense Tracker API

## Overview

Expense Tracker API is a RESTful service for managing personal expenses. It allows users to retrieve, create, update, and delete expense records, with data persisted in a PostgreSQL database.

## Features

- Retrieve all expenses
- Retrieve a single expense by ID
- Create a new expense
- Update an existing expense
- Delete an expense
- Data persistence using PostgreSQL and SQLAlchemy ORM
- Automatic request validation and error handling via Pydantic and FastAPI

## Tech Stack

- **Python 3.10+**
- **FastAPI** – Web framework for building APIs
- **SQLAlchemy** – ORM for database access
- **psycopg** – PostgreSQL database driver
- **Pydantic** – Data validation and settings management
- **python-dotenv** – Environment variable management

## Project Structure

```
expense-tracker-api/
├── main.py                # FastAPI application entry point and route handlers
├── pyproject.toml         # Project dependencies and configuration
├── src/
│   ├── models.py          # Pydantic models for request/response validation
│   └── db/
│       ├── database.py    # Database connection and session management
│       └── db_models.py   # SQLAlchemy ORM models
└── ...
```

## Prerequisites

- Python 3.10 or higher
- PostgreSQL database (running and accessible)

## Installation

1. **Clone the repository:**
   ```sh
   git clone <repository-url>
   cd expense-tracker-api
   ```
2. **(Optional) Create and activate a virtual environment:**
   ```sh
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   # OR, if requirements.txt is not present:
   pip install fastapi uvicorn sqlalchemy psycopg python-dotenv
   ```

## Environment Variables

The application requires a PostgreSQL connection string set as an environment variable. You can use a `.env` file in the project root:

```
DATABASE_URL=postgresql+psycopg://<user>:<password>@<host>:<port>/<database>
```

- The application will not start without `DATABASE_URL` set.
- Environment variables are loaded automatically via `python-dotenv`.

## Database Setup

- Ensure your PostgreSQL database is running and accessible.
- Create a database for the application if it does not exist.
- The database schema (table `expenses`) must be created before running the app. **No migration tool is included; you must create the schema manually or with your preferred tool.**

Example SQL for table creation:

```sql
CREATE TABLE expenses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    amount NUMERIC(12, 2),
    category VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE,
    updated_at TIMESTAMP WITH TIME ZONE
);
```

## Running the Application

Start the FastAPI server locally with Uvicorn:

```sh
uvicorn main:app --reload
```

- The API will be available at: `http://127.0.0.1:8000/`
- Interactive API docs: `http://127.0.0.1:8000/docs`

## API Documentation

### Get All Expenses

- **Endpoint:** `GET /api/expenses`
- **Response:** `200 OK` – List of all expenses

### Get Single Expense

- **Endpoint:** `GET /api/expenses/{item_id}`
- **Path Parameter:** `item_id` (integer, required)
- **Response:** `200 OK` – Expense object
- **Error:** `404 Not Found` if item does not exist

### Create Expense

- **Endpoint:** `POST /api/expenses`
- **Request Body:**
  ```json
  {
    "title": "string",
    "amount": 0.0,
    "category": "string"
  }
  ```
- **Response:** `201 Created` – Created expense object (includes `id`, `created_at`, `updated_at`)
- **Validation:** Missing or invalid fields return `422 Unprocessable Entity`

### Update Expense

- **Endpoint:** `PUT /api/expenses/{item_id}`
- **Path Parameter:** `item_id` (integer, required)
- **Request Body:**
  ```json
  {
    "title": "string",
    "amount": 0.0,
    "category": "string"
  }
  ```
- **Response:** `200 OK` – Updated expense object
- **Error:** `404 Not Found` if item does not exist

### Delete Expense

- **Endpoint:** `DELETE /api/expenses/{item_id}`
- **Path Parameter:** `item_id` (integer, required)
- **Response:** `204 No Content` – Expense deleted
- **Error:** `404 Not Found` if item does not exist

## Usage Examples

### Retrieve All Expenses

```sh
curl http://127.0.0.1:8000/api/expenses
```

### Create a New Expense

```sh
curl -X POST http://127.0.0.1:8000/api/expenses \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Lunch",
    "amount": 12.50,
    "category": "Food"
  }'
```

### Update an Expense

```sh
curl -X PUT http://127.0.0.1:8000/api/expenses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Lunch (updated)",
    "amount": 13.00,
    "category": "Food"
  }'
```

### Delete an Expense

```sh
curl -X DELETE http://127.0.0.1:8000/api/expenses/1
```

## Testing

No automated tests are present in the current implementation.

## Error Handling

- **404 Not Found:** Returned if an expense with the specified ID does not exist.
- **422 Unprocessable Entity:** Returned automatically by FastAPI if request data is missing required fields or is invalid.

## Future Improvements

- Add automated database migrations
- Implement user authentication
- Add automated tests
- Add deployment configuration (Docker, cloud, etc.)

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

---

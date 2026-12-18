# Expense Tracker API

## Overview

Expense Tracker API is a simple RESTful service for managing personal expenses. It allows users to retrieve, create, and update expense records.

## Features

- Retrieve all expenses
- Retrieve a single expense by ID
- Create a new expense
- Update an existing expense
- In-memory data storage using Python lists (no database yet)
- Automatic request validation and error handling via Pydantic and FastAPI

## Tech Stack

- **Python 3.10+**
- **FastAPI** – Web framework for building APIs
- **Pydantic** – Data validation and settings management

## Project Structure

```
expense-tracker-api/
├── main.py                # FastAPI application entry point and route handlers
└── src/
    ├── expenses.py        # In-memory expense data
    └── models.py          # Pydantic models for request/response validation
```

## Prerequisites

- Python 3.10 or higher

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
   pip install fastapi uvicorn
   ```

## Environment Variables

No environment variables are required for the current implementation.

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
    "category": "string",
    "date": "YYYY-MM-DD",
    "created_at": "YYYY-MM-DD HH:MM:SS",
    "updated_at": "YYYY-MM-DD HH:MM:SS"
  }
  ```
- **Response:** `201 Created` – Created expense object
- **Validation:** Missing or invalid fields return `422 Unprocessable Entity`

### Update Expense

- **Endpoint:** `PUT /api/expenses/{item_id}`
- **Path Parameter:** `item_id` (integer, required)
- **Request Body:**
  ```json
  {
    "title": "string",
    "amount": 0.0,
    "category": "string",
    "date": "YYYY-MM-DD",
    "created_at": "YYYY-MM-DD HH:MM:SS",
    "updated_at": "YYYY-MM-DD HH:MM:SS"
  }
  ```
- **Response:** `200 OK` – Updated expense object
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
    "category": "Food",
    "date": "2026-06-11",
    "created_at": "2026-06-11 13:00:00",
    "updated_at": "2026-06-11 13:00:00"
  }'
```

### Update an Expense

```sh
curl -X PUT http://127.0.0.1:8000/api/expenses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Lunch (updated)",
    "amount": 13.00,
    "category": "Food",
    "date": "2026-06-11",
    "created_at": "2026-06-11 13:00:00",
    "updated_at": "2026-06-11 14:00:00"
  }'
```

## Testing

No automated tests are present in the current implementation.

## Error Handling

- **404 Not Found:** Returned if an expense with the specified ID does not exist.
- **422 Unprocessable Entity:** Returned automatically by FastAPI if request data is missing required fields or is invalid.

## Future Improvements

- Add persistent database storage
- Implement user authentication
- Add automated tests
- Add deployment configuration (Docker, cloud, etc.)

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

---

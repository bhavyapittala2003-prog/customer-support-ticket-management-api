# Customer Support Ticket Management API

A beginner-friendly REST API built with FastAPI, MySQL, SQLAlchemy and Pydantic.

## Features
- Create, view, update and delete support tickets
- Ticket status and priority management
- Assign tickets to agents by name
- Add, list and delete ticket replies
- Create, list and delete ticket categories
- Filter tickets and paginate results
- Ticket summary counts

## Setup (Windows)

1. Create a MySQL database:
   ```sql
   CREATE DATABASE customer_support_db;
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and enter your MySQL password.

5. Start the server from the project root:
   ```bash
   uvicorn app.main:app --reload
   ```

6. Open `http://127.0.0.1:8000/docs` to test the endpoints.

Tables are created automatically when the application starts, provided the database exists and the MySQL credentials are correct.

## Main endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/categories/` | Create category |
| GET | `/categories/` | List categories |
| DELETE | `/categories/{category_id}` | Delete category |
| POST | `/tickets/` | Create ticket |
| GET | `/tickets/` | List/filter tickets |
| GET | `/tickets/{ticket_id}` | Get one ticket |
| PUT | `/tickets/{ticket_id}` | Update ticket |
| DELETE | `/tickets/{ticket_id}` | Delete ticket |
| PATCH | `/tickets/{ticket_id}/assign` | Assign agent |
| PATCH | `/tickets/{ticket_id}/status` | Change status |
| POST | `/tickets/{ticket_id}/replies/` | Add reply |
| GET | `/tickets/{ticket_id}/replies/` | List replies |
| DELETE | `/tickets/{ticket_id}/replies/{reply_id}` | Delete reply |
| GET | `/tickets/summary` | Ticket counts |

## Example request bodies

Create category:
```json
{"name": "Technical Support"}
```

Create ticket:
```json
{
  "title": "Unable to log in",
  "description": "I receive an error when trying to sign in.",
  "customer_name": "Asha",
  "customer_email": "asha@example.com",
  "priority": "High",
  "category_id": 1
}
```

Assign ticket:
```json
{"assigned_agent": "Rahul"}
```

Change status:
```json
{"status": "In Progress"}
```

Add reply:
```json
{
  "author_name": "Rahul",
  "message": "I am checking this issue."
}
```

Ticket filters:
`GET /tickets/?status=Open&priority=High&skip=0&limit=10`

Allowed statuses: `Open`, `In Progress`, `Resolved`, `Closed`.

Allowed priorities: `Low`, `Medium`, `High`, `Urgent`.

> This project has no login, authentication or authorization. Anyone who can access the API can use its endpoints. Use this design for learning/local development, not as-is for a public production service.

🎫 Customer Support Ticket Management API

🚀 A Python + FastAPI + MySQL based REST API designed to efficiently manage customer complaints, support tickets, ticket categories, agent assignments, and customer communication.

---

## 🌟 Project Overview

The Customer Support Ticket Management API is a backend application developed using **Python, FastAPI, MySQL, SQLAlchemy, and Pydantic**.

It helps organizations manage customer complaints efficiently by providing a centralized system for creating, tracking, updating, and resolving support tickets.

For example, when a customer experiences a payment failure or login issue, the support team can create a ticket, assign it to an employee, update its status, and communicate through replies.

The application provides REST API endpoints for:

🎫 Ticket management  
📂 Category management  
👨‍💻 Support agent assignment  
🔄 Ticket status management  
💬 Ticket replies and communication  
🔍 Ticket filtering  
📄 Pagination  
📊 Ticket summary statistics  

✨ **This project is developed without authentication to focus on REST API development and backend fundamentals.**

---

## ✨ Features

### 🎫 1. Customer Ticket Management

The system provides complete CRUD functionality for managing customer support tickets.

You can:

➕ Create new support tickets  
📋 View all customer tickets  
🔍 Retrieve a ticket using its ID  
✏️ Update ticket information  
🗑️ Delete existing tickets  

Each ticket contains:

🆔 Ticket ID  
🏷️ Ticket Title  
📝 Complaint Description  
👤 Customer Name  
📧 Customer Email  
🚦 Ticket Status  
⚡ Priority Level  
👨‍💻 Assigned Agent  
📂 Category ID  
🕒 Created Date  
🔄 Updated Date  

### 📂 2. Category Management

The system allows support teams to organize customer complaints into different categories.

Example categories:

🛠️ Technical Support  
💳 Billing  
👤 Account Issues  
📦 General Support  

You can:

➕ Create new categories  
📋 View all categories  
🔍 Retrieve a category by ID  
🗑️ Delete categories  
🚫 Prevent duplicate category names  

When a category is deleted, its associated tickets are automatically detached from that category by setting their `category_id` to NULL.

### 🚦 3. Ticket Status Management

The system tracks the progress of customer complaints through different statuses.

📋 Available Ticket Statuses:

| Status | Description |
|---|---|
| 🟠 Open | Newly created customer complaint |
| 🔵 In Progress | Support team is investigating the issue |
| 🟢 Resolved | Customer issue has been resolved |
| ⚫ Closed | Ticket has been closed |

You can update ticket status using a dedicated PATCH endpoint.

Example:

```json
{
    "status": "In Progress"
}
```

### ⚡ 4. Ticket Priority Management

Every support ticket can have a priority level to help support teams identify important complaints.

🚦 Available Priorities:

🔵 Low  
🟡 Medium  
🟠 High  
🔴 Urgent  

Example:

```json
{
    "priority": "Urgent"
}
```

This helps support teams prioritize customer complaints.

### 👨‍💻 5. Support Agent Assignment

The system allows tickets to be assigned to support employees.

For example, a manager can assign a payment-related complaint to an employee named Rahul.

You can:

👨‍💻 Assign tickets to employees by name  
🔄 Update the assigned employee  
📋 View the assigned employee in ticket details  

Example request:

```json
{
    "assigned_agent": "Rahul"
}
```

The assigned employee name is stored in the `assigned_agent` field of the ticket.

### 💬 6. Ticket Replies Management

The system allows support employees and customers to maintain communication related to individual tickets.

You can:

➕ Add replies to a ticket  
📋 View all replies associated with a ticket  
🗑️ Delete a particular reply  
🔗 Associate replies with their respective tickets  

Each reply contains:

🆔 Reply ID  
🎫 Ticket ID  
👤 Author Name  
💬 Message  
🕒 Created Date  

Example:

```json
{
    "author_name": "Rahul",
    "message": "We are investigating your payment issue."
}
```

One ticket can contain multiple replies.

### 🔍 7. Ticket Filtering

The system supports filtering tickets based on different conditions.

You can filter tickets by:

🚦 Ticket Status  
⚡ Priority  
📧 Customer Email  
📂 Category ID  

Example:

```http
GET /tickets/?status=Open&priority=High
```

This retrieves tickets matching the selected status and priority.

### 📄 8. Pagination

The application supports pagination to retrieve ticket records in smaller groups.

Available parameters:

⏭️ `skip` – Number of records to skip  
📋 `limit` – Maximum number of records to retrieve  

Example:

```http
GET /tickets/?skip=0&limit=5
```

The application supports a maximum limit of 100 records per request.

### 📊 9. Ticket Summary and Statistics

The system provides a summary endpoint to monitor customer support activity.

It calculates:

🎫 Total Tickets  
🟠 Open Tickets  
🔵 In Progress Tickets  
🟢 Resolved Tickets  
⚫ Closed Tickets  

Example response:

```json
{
    "total_tickets": 100,
    "open_tickets": 20,
    "in_progress_tickets": 15,
    "resolved_tickets": 50,
    "closed_tickets": 15
}
```

💡 The values above are illustrative. Actual counts depend on the database records.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Backend application development |
| ⚡ FastAPI | REST API development |
| 🐬 MySQL | Relational database management |
| 🗃️ SQLAlchemy | Object Relational Mapping (ORM) |
| 🔌 PyMySQL | Python-MySQL connectivity |
| 📋 Pydantic | Request data validation |
| 🚀 Uvicorn | ASGI server |
| 🔐 python-dotenv | Environment variable configuration |
| 📖 Swagger UI | API documentation and testing |
| 🐙 Git & GitHub | Version control and project hosting |

---

## 📁 Project Structure

```text
📦 customer-support-ticket-management-api
│
├── 📂 app
│   │
│   ├── 🐍 __init__.py
│   ├── 🐍 main.py
│   ├── 🐍 database.py
│   ├── 🐍 models.py
│   ├── 🐍 schemas.py
│   │
│   └── 📂 routes
│       ├── 🐍 __init__.py
│       ├── 🐍 categories.py
│       ├── 🐍 tickets.py
│       └── 🐍 replies.py
│
├── 📄 .env.example
├── 📄 .gitignore
├── 📄 README.md
└── 📦 requirements.txt
```

### 📌 File Descriptions

| File | Description |
|---|---|
| `main.py` | Initializes the FastAPI application and registers routers |
| `database.py` | Configures MySQL connection and database sessions |
| `models.py` | Defines database tables using SQLAlchemy |
| `schemas.py` | Defines Pydantic request and response schemas |
| `categories.py` | Contains category-related API endpoints |
| `tickets.py` | Contains ticket-related API endpoints |
| `replies.py` | Contains ticket reply-related API endpoints |
| `.env.example` | Provides example database configuration |
| `requirements.txt` | Contains required Python dependencies |

---

## 🏗️ Application Architecture

The application follows a modular architecture by separating API routes, database configuration, models, and schemas.

```text
             🌐 Client / Swagger UI
                       |
                       ▼
                 ⚡ FastAPI App
                    main.py
                       |
                       ▼
                  📂 API Routers
                       |
          ┌────────────┼────────────┐
          ▼            ▼            ▼
       📂 Categories  🎫 Tickets   💬 Replies
          Router       Router       Router
          └────────────┼────────────┘
                       |
                       ▼
                📋 Pydantic Schemas
                 Data Validation
                       |
                       ▼
                 🗃️ SQLAlchemy ORM
                       |
                       ▼
                 🐬 MySQL Database
```

### 🔄 Request Flow

1. 🌐 Client sends an HTTP request.
2. ⚡ FastAPI receives the request.
3. 📂 The appropriate router handles the request.
4. 📋 Pydantic validates the request data.
5. 🗃️ SQLAlchemy performs database operations.
6. 🐬 MySQL stores or retrieves the information.
7. 📤 FastAPI returns the response.

---

## 🗄️ Database

The application uses a MySQL database named:

`customer_support_db`

The database contains three main tables.

### 📋 1. categories

Stores different types of customer complaints.

| Column | Description |
|---|---|
| 🆔 id | Primary key |
| 🏷️ name | Unique category name |

Example:

| id | name |
|---|---|
| 1 | Technical Support |
| 2 | Billing |
| 3 | Account Issues |

### 🎫 2. tickets

Stores customer complaints and their details.

| Column | Description |
|---|---|
| 🆔 id | Ticket primary key |
| 🏷️ title | Ticket title |
| 📝 description | Complaint description |
| 👤 customer_name | Customer name |
| 📧 customer_email | Customer email |
| 🚦 status | Current ticket status |
| ⚡ priority | Ticket priority |
| 👨‍💻 assigned_agent | Assigned employee |
| 🔗 category_id | Foreign key referencing categories |
| 🕒 created_at | Ticket creation time |
| 🔄 updated_at | Last update time |

### 💬 3. replies

Stores messages associated with customer support tickets.

| Column | Description |
|---|---|
| 🆔 id | Reply primary key |
| 🔗 ticket_id | Foreign key referencing tickets |
| 👤 author_name | Reply author |
| 💬 message | Reply content |
| 🕒 created_at | Reply creation time |

### 🔗 Database Relationships

**📂 Categories → 🎫 Tickets**

One category can have multiple tickets.

Relationship: One-to-Many.

```text
📂 Categories
      |
      | 1
      |
      ▼
🎫 Multiple Tickets
```

**🎫 Tickets → 💬 Replies**

One ticket can have multiple replies.

Relationship: One-to-Many.

```text
🎫 Tickets
     |
     | 1
     |
     ▼
💬 Multiple Replies
```

The application uses foreign keys and SQLAlchemy relationships to maintain these connections.

📝 When a category is deleted, associated tickets are detached from it.

📝 When a ticket is deleted through the application, its associated replies are also deleted through SQLAlchemy's delete-orphan cascade.

---

## 🌐 API Endpoints

The application provides RESTful API endpoints organized into three main routers.

### 📂 Categories Router

| HTTP Method | Endpoint | Description |
|---|---|---|
| 🟢 POST | `/categories/` | Create a category |
| 🔵 GET | `/categories/` | View all categories |
| 🔵 GET | `/categories/{category_id}` | Get category by ID |
| 🔴 DELETE | `/categories/{category_id}` | Delete a category |

### 🎫 Tickets Router

| HTTP Method | Endpoint | Description |
|---|---|---|
| 🟢 POST | `/tickets/` | Create a support ticket |
| 🔵 GET | `/tickets/` | View and filter tickets |
| 🔵 GET | `/tickets/summary` | Get ticket statistics |
| 🔵 GET | `/tickets/{ticket_id}` | Get ticket by ID |
| 🟡 PUT | `/tickets/{ticket_id}` | Update ticket details |
| 🟠 PATCH | `/tickets/{ticket_id}/assign` | Assign ticket to an agent |
| 🟠 PATCH | `/tickets/{ticket_id}/status` | Update ticket status |
| 🔴 DELETE | `/tickets/{ticket_id}` | Delete a ticket |

### 💬 Ticket Replies Router

| HTTP Method | Endpoint | Description |
|---|---|---|
| 🟢 POST | `/tickets/{ticket_id}/replies/` | Add a reply |
| 🔵 GET | `/tickets/{ticket_id}/replies/` | View ticket replies |
| 🔴 DELETE | `/tickets/{ticket_id}/replies/{reply_id}` | Delete a reply |

### 🏠 Home Endpoint

| HTTP Method | Endpoint | Description |
|---|---|---|
| 🔵 GET | `/` | Check whether the API is running |

---

## 📝 Example API Requests

### 📂 Create Category

**POST** `/categories/`

```json
{
    "name": "Technical Support"
}
```

### 🎫 Create Ticket

**POST** `/tickets/`

```json
{
    "title": "Payment failed",
    "description": "My payment was deducted but the order was not confirmed.",
    "customer_name": "Priya",
    "customer_email": "priya@gmail.com",
    "priority": "Urgent",
    "category_id": 1
}
```

### 👨‍💻 Assign Agent

**PATCH** `/tickets/1/assign`

```json
{
    "assigned_agent": "Rahul"
}
```

### 🚦 Update Ticket Status

**PATCH** `/tickets/1/status`

```json
{
    "status": "In Progress"
}
```

### 💬 Add Ticket Reply

**POST** `/tickets/1/replies/`

```json
{
    "author_name": "Rahul",
    "message": "We are investigating your payment issue."
}
```

💡 Use the actual category and ticket IDs returned by your API. The IDs above are examples.

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 📌 Prerequisites

Install the following:

- 🐍 Python 3.10 or later
- 🐬 MySQL Server
- 💻 Visual Studio Code (optional)
- 🐙 Git

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/bhavyapittala2003-prog/customer-support-ticket-management-api.git
```

Navigate into the project directory:

```bash
cd customer-support-ticket-management-api
```

### 2️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

### 3️⃣ Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Create the MySQL Database

Open MySQL Workbench or MySQL Command Line Client.

Execute:

```sql
CREATE DATABASE customer_support_db;
```

Verify the database:

```sql
SHOW DATABASES;
```

### 🔐 6️⃣ Configure Database Connection

⚠️ **IMPORTANT: Never upload your actual MySQL password or `.env` file to GitHub.**

Create a `.env` file in the project root.

Copy the contents of `.env.example` and update your credentials:

```env
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=customer_support_db
```

The application loads these environment variables using `python-dotenv`.

The MySQL connection is created using SQLAlchemy with the `mysql+pymysql` driver.

🚫 Do not commit your `.env` file or database passwords to GitHub.

### 7️⃣ Run the Application

Start the FastAPI server from the project root:

```bash
uvicorn app.main:app --reload
```

The application runs at:

```text
http://127.0.0.1:8000
```

The application automatically creates its tables when it starts, provided the MySQL database exists and the credentials are correct.

---

## 📖 API Documentation & Testing

The project uses **Swagger UI** for API documentation and testing.

🌐 Open Swagger UI:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

📚 Open ReDoc:

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### 🧪 How to Test an API

1. Open Swagger UI.
2. Expand the required endpoint.
3. Click **Try it out**.
4. Enter the required parameters or JSON request body.
5. Click **Execute**.
6. Check the server response and HTTP status code.

### 🧪 Recommended Testing Sequence

1. 📂 Create a category.
2. 🎫 Create a customer ticket.
3. 🔍 Retrieve the ticket.
4. 👨‍💻 Assign the ticket to an agent.
5. 🚦 Update its status.
6. 💬 Add a reply.
7. 📋 Retrieve all replies.
8. 🔎 Test ticket filtering.
9. 📄 Test pagination.
10. 📊 Retrieve ticket summary.
11. 🗑️ Test delete operations.

---

## 🔄 Complete Real-World Workflow

Consider a customer named Priya who experiences a payment failure.

📌 **Scenario:**

1️⃣ Priya submits a payment complaint.

2️⃣ The support team creates a new ticket under the Billing category.

3️⃣ The ticket receives an automatically generated ID and an initial status of Open.

4️⃣ The manager assigns the complaint to Rahul.

5️⃣ Rahul investigates the issue and updates the status to In Progress.

6️⃣ Rahul adds a reply to the ticket.

7️⃣ After resolving the payment issue, Rahul updates the status to Resolved.

8️⃣ The support team can view the ticket summary to monitor overall complaint activity.

🎯 This workflow demonstrates how categories, tickets, agent assignments, statuses, and replies work together.

---

## 📋 Data Validation

The application uses Pydantic schemas to validate incoming API requests.

### 🎫 Ticket Validation

| Field | Validation |
|---|---|
| 🏷️ Title | 3–200 characters |
| 📝 Description | Minimum 5 characters |
| 👤 Customer Name | 2–120 characters |
| 📧 Customer Email | Valid email format |
| ⚡ Priority | Low, Medium, High, Urgent |
| 🔗 Category ID | Optional; must reference an existing category when provided |

### 📂 Category Validation

🏷️ Category name must contain between 2 and 100 characters.

🚫 Duplicate category names are rejected.

### 💬 Reply Validation

👤 Author name must contain between 2 and 120 characters.

💬 Message must contain at least 1 character.

---

## 🚦 HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 🟢 200 | Successful request |
| 🟢 201 | Resource created successfully |
| 🟢 204 | Resource deleted successfully |
| 🟠 400 | Bad request, such as duplicate category |
| 🔴 404 | Requested resource not found |
| 🟡 422 | Request validation error |

---

## 🎯 Key Benefits

✅ Provides centralized customer complaint management.

✅ Organizes complaints using categories.

✅ Supports complete ticket CRUD operations.

✅ Helps support teams assign complaints to employees.

✅ Tracks ticket progress using status management.

✅ Maintains communication through ticket replies.

✅ Provides filtering and pagination for ticket retrieval.

✅ Generates ticket statistics for monitoring support activity.

✅ Uses relational database relationships to organize data.

✅ Demonstrates practical REST API development.

---

## 🚀 Future Improvements

The project can be enhanced further with:

🔐 JWT-based user authentication  
👥 Role-based access control  
👨‍💻 Dedicated support agent management  
📧 Automated email notifications  
📎 File attachments for customer complaints  
🔔 Real-time ticket notifications  
🔍 Advanced ticket search  
🧪 Automated testing using Pytest  
📊 Admin dashboard and analytics  
🗃️ Database migrations using Alembic  
☁️ Cloud deployment  

---

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

🐍 Python backend development  
⚡ REST API development using FastAPI  
🔄 CRUD operations  
🗃️ MySQL database management  
🔌 Database connectivity using PyMySQL  
🧩 SQLAlchemy ORM  
📋 Pydantic data validation  
🔗 One-to-Many database relationships  
💉 Dependency injection using `Depends()`  
🌐 HTTP methods and status codes  
🔍 API filtering and pagination  
📖 API testing using Swagger UI  
🐙 Git and GitHub version control  

---

## 🔐 Security Note

⚠️ This project does not currently implement authentication or authorization.

Anyone who can access the API can use its available endpoints.

The application is intended for learning and local development. Additional security controls should be implemented before using it in a public production environment.

Database credentials should always be stored in environment variables and must never be committed to GitHub.

---

## 👩‍💻 Author

**Bhavya Pittala**

🐙 GitHub: [bhavyapittala2003-prog](https://github.com/bhavyapittala2003-prog)

📌 Project: Customer Support Ticket Management API

🐍 Backend: Python + FastAPI

🗄️ Database: MySQL

⚡ ORM: SQLAlchemy

---

⭐ If you find this project useful, consider giving it a star!

💻 Built with Python + FastAPI + MySQL ❤️
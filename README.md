# Organization Management Service

A backend service for creating and managing organizations using a **multi-tenant architecture**, built with **FastAPI** and **MongoDB**.  
Each organization is isolated using its own MongoDB collection, while a **Master Database** maintains global metadata and admin credentials.

---

## Features

- Multi-tenant organization management
- Dynamic MongoDB collection creation per organization
- Centralized Master Database for organization metadata
- Secure admin authentication using JWT
- Password hashing using bcrypt
- RESTful APIs with automatic Swagger documentation
- Modular and clean backend architecture

---

## Tech Stack

- **Backend Framework:** FastAPI (Python)
- **Database:** MongoDB
- **Authentication:** JWT (JSON Web Tokens)
- **Password Security:** bcrypt
- **Database Driver:** Motor (Async MongoDB Driver)
- **API Documentation:** Swagger UI

---

## High-Level Architecture

The diagram below represents the overall system design and data flow.

![High Level Architecture](./architecture.png)

### Overview

- Clients interact with the FastAPI backend via REST APIs
- API requests are routed through controllers to the service layer
- The Master Database stores organization metadata and admin credentials
- Each organization has its own dynamically created MongoDB collection, ensuring data isolation

---

## Project Structure

organization-management-service/
│
├── app/
│ ├── main.py # Application entry point

│ ├── config.py # Environment configuration

│ ├── db.py # MongoDB connection & helpers

│ ├── utils.py # JWT & password utilities

│ ├── schemas.py # Pydantic request/response models

│ ├── auth.py # Authentication middleware

│ ├── services.py # Business logic

│ └── routers/

│ ├── org.py # Organization APIs

│ └── admin.py # Admin authentication APIs
│

├── .env # Environment variables

├── requirements.txt # Python dependencies

└── README.md

yaml
Copy code

---

## API Endpoints

### Organization APIs

| Method | Endpoint        | Description                              |
|------:|-----------------|------------------------------------------|
| POST  | `/org/create`   | Create a new organization                |
| GET   | `/org/get`      | Get organization details                 |
| PUT   | `/org/update`   | Update organization and migrate data     |
| DELETE| `/org/delete`   | Delete organization (admin only)         |

### Admin APIs

| Method | Endpoint        | Description                              |
|------:|-----------------|------------------------------------------|
| POST  | `/admin/login`  | Admin login and JWT generation            |

---

## Getting Started (Windows)

### Prerequisites

- Python 3.10 or higher
- MongoDB (installed locally or via Docker)
- VS Code

---

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/organization-management-service.git
cd organization-management-service
# Organization Management Service

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- MongoDB
- Git

### 2. Create and Activate Virtual Environment

Create a virtual environment:
```bash
python -m venv .venv
```

Activate the virtual environment:
```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Install all required Python packages:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and add the following values:
```env
MONGO_URI=mongodb://localhost:27017
MASTER_DB_NAME=master_db
JWT_SECRET=supersecretkey
JWT_ALGORITHM=HS256
```

### 5. Start the Application

Run the FastAPI application using Uvicorn:
```bash
uvicorn app.main:app --reload
```

### 6. Open API Documentation

Open the Swagger UI in your browser:
```
http://127.0.0.1:8000/docs
```

## Sample API Flow

### Create Organization

Send the following JSON payload to the create organization endpoint:
```json
{
  "organization_name": "MyCompany",
  "email": "admin@mycompany.com",
  "password": "Admin123"
}
```

### Admin Login

Use the admin credentials to log in:
```json
{
  "email": "admin@mycompany.com",
  "password": "Admin123"
}
```

A JWT access token will be returned on successful authentication.

### Authorization

Include the JWT token in the request header for protected endpoints:
```
Authorization: Bearer <token>
```

## Security

- Passwords are securely hashed using bcrypt
- JWT tokens are used to protect sensitive endpoints
- Authorization is enforced using the Authorization header
- Admins can only modify or delete their own organization

## Design Decisions

- **FastAPI** was chosen for its high performance and automatic API documentation
- **MongoDB** supports dynamic collection creation for multi-tenant architectures
- A **Master Database** pattern centralizes metadata while isolating tenant data
- **JWT-based authentication** enables stateless and secure access control
- Clear separation of concerns improves maintainability and scalability

## Git Commands (Push Project to GitHub)

Use the following commands to push the project to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Organization Management Service"
git branch -M main
git remote add origin https://github.com/<your-username>/organization-management-service.git
git push -u origin main
```

Replace `<your-username>` with your GitHub username.

## Notes

- Organization collections follow the naming pattern `org_<organization_name>`
- Renaming an organization triggers:
  - Creation of a new collection
  - Migration of existing data
  - Removal of the old collection

## Author

Developed as part of a Backend Intern Assignment to demonstrate backend system design, authentication, and multi-tenant architecture principles.
Author
Developed as part of a Backend Intern Assignment to demonstrate backend system design, authentication, and multi-tenant architecture principles.


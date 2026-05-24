#  Employee Management REST API
This project demonstrates core backend concepts such as REST APIs, HTTP methods, request validation, and API documentation using a simple REST API built using FastAPI that performs CRUD operations on employee data.

# Features

- Create Employee
- View All Employees
- View Employee by ID
- Update Employee
- Delete Employee
- Basic Login Authentication
- Auto-generated API Documentation (Swagger/OpenAPI)

# Tech Stack

- Python
- FastAPI
- Uvicorn

# Project Structure
app/
├── main.py
├── routes.py
├── models.py 
├── database.py

# How to Run the Project

## 1. Install dependencies
pip install -r requirements.txt

## 2. Start the server
uvicorn app.main:app --reload

## 3. API Base URL
http://127.0.0.1:8000

# API Endpoints

## Employee APIs

- POST /employees -> Create employee  
- GET /employees -> Get all employees  
- GET /employees/{id} -> Get employee by ID  
- PUT /employees/{id} -> Update employee  
- DELETE /employees/{id} -> Delete employee  

## Authentication

- POST /login -> Login user

# API Documentation
Swagger UI is used for API testing and documentation.
After running the server, open:
http://127.0.0.1:8000/docs



# Author
Developed as part of backend development assignment.

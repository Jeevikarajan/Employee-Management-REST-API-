from fastapi import APIRouter, HTTPException
from .models import Employee
from .database import employees
from pydantic import BaseModel
router = APIRouter()

# CREATE
@router.post("/employees")
def create_employee(emp: Employee):
    employees.append(emp)
    return emp

# READ ALL
@router.get("/employees")
def get_all():
    return employees

# READ ONE
@router.get("/employees/{emp_id}")
def get_one(emp_id: int):
    for emp in employees:
        if emp.id == emp_id:
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")

# UPDATE
@router.put("/employees/{emp_id}")
def update(emp_id: int, updated: Employee):
    for i in range(len(employees)):
        if employees[i].id == emp_id:
            employees[i] = updated
            return updated
    raise HTTPException(status_code=404, detail="Employee not found")

# DELETE
@router.delete("/employees/{emp_id}")
def delete(emp_id: int):
    for i in range(len(employees)):
        if employees[i].id == emp_id:
            return employees.pop(i)
    raise HTTPException(status_code=404, detail="Employee not found")

# SIMPLE LOGIN
@router.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "1234":
        return {"message": "Login successful"}
    return {"message": "Invalid credentials"}
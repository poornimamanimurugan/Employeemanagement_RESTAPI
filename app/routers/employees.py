
import sqlite3

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from app.database import get_connection

from app.models import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from app.auth import verify_api_key


router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(verify_api_key)]
)


# --------------------------------------------------
# 1. CREATE EMPLOYEE
# --------------------------------------------------

@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(employee: EmployeeCreate):

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            INSERT INTO employees (
                full_name,
                email,
                department,
                designation,
                salary
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                employee.full_name,
                str(employee.email),
                employee.department,
                employee.designation,
                employee.salary
            )
        )

        connection.commit()

        employee_id = cursor.lastrowid

        result = connection.execute(
            "SELECT * FROM employees WHERE id = ?",
            (employee_id,)
        ).fetchone()

        return dict(result)

    except sqlite3.IntegrityError as error:

        connection.rollback()

        if "UNIQUE constraint failed" in str(error):

            raise HTTPException(
                status_code=409,
                detail="Employee email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Unable to create employee"
        )

    finally:
        connection.close()


# --------------------------------------------------
# 2. GET ALL EMPLOYEES
# --------------------------------------------------

@router.get(
    "/",
    response_model=list[EmployeeResponse]
)
def get_all_employees():

    connection = get_connection()

    try:

        employees = connection.execute(
            """
            SELECT * FROM employees
            ORDER BY id
            """
        ).fetchall()

        return [
            dict(employee)
            for employee in employees
        ]

    finally:
        connection.close()


# --------------------------------------------------
# 3. GET EMPLOYEE BY ID
# --------------------------------------------------

@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee(employee_id: int):

    connection = get_connection()

    try:

        employee = connection.execute(
            """
            SELECT * FROM employees
            WHERE id = ?
            """,
            (employee_id,)
        ).fetchone()

        if employee is None:

            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return dict(employee)

    finally:
        connection.close()


# --------------------------------------------------
# 4. UPDATE EMPLOYEE
# --------------------------------------------------

@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee: EmployeeUpdate
):

    connection = get_connection()

    try:

        existing_employee = connection.execute(
            """
            SELECT * FROM employees
            WHERE id = ?
            """,
            (employee_id,)
        ).fetchone()

        if existing_employee is None:

            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.execute(
            """
            UPDATE employees

            SET
                full_name = ?,
                email = ?,
                department = ?,
                designation = ?,
                salary = ?

            WHERE id = ?
            """,
            (
                employee.full_name,
                str(employee.email),
                employee.department,
                employee.designation,
                employee.salary,
                employee_id
            )
        )

        connection.commit()

        updated_employee = connection.execute(
            """
            SELECT * FROM employees
            WHERE id = ?
            """,
            (employee_id,)
        ).fetchone()

        return dict(updated_employee)

    except sqlite3.IntegrityError as error:

        connection.rollback()

        if "UNIQUE constraint failed" in str(error):

            raise HTTPException(
                status_code=409,
                detail="Employee email already exists"
            )

        raise HTTPException(
            status_code=400,
            detail="Unable to update employee"
        )

    finally:
        connection.close()


# --------------------------------------------------
# 5. DELETE EMPLOYEE
# --------------------------------------------------

@router.delete("/{employee_id}")
def delete_employee(employee_id: int):

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            DELETE FROM employees
            WHERE id = ?
            """,
            (employee_id,)
        )

        if cursor.rowcount == 0:

            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.commit()

        return {
            "message": "Employee deleted successfully",
            "employee_id": employee_id
        }

    finally:
        connection.close()
'''
We will implement five API endpoints:
HTTP method	  Endpoint	          Operation
POST	    /employees/	          Add employee
GET	        /employees/	          View all employees
GET	        /employees/{id}	      View one employee
PUT	        /employees/{id}	      Update employee
DELETE	    /employees/{id}	      Delete employee'''

'''
The application:
1. Receives employee information.
2. Checks API authentication.
3. Validates the employee information.
4. Executes an SQL INSERT query.
5. Saves the record.
6. Retrieves the newly created employee.
7. Returns the employee details in JSON.
This is an example of a complete backend workflow.'''
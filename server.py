
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Employee Management System")

# Employee storage using a list
employees = []


# 1. ADD EMPLOYEE
@mcp.tool()
def add_employee(emp_id: str, name: str, department: str, salary: float):
    """Add a new employee with ID, name, department and salary."""

    emp_id = emp_id.strip()
    name = name.strip()
    department = department.strip()

    # Input validation
    if not emp_id or not name or not department:
        return {"success": False, "message": "All fields are required."}

    if salary <= 0:
        return {"success": False, "message": "Salary must be greater than zero."}

    # Check duplicate employee ID
    for emp in employees:
        if emp["id"] == emp_id:
            return {"success": False, "message": "Employee ID already exists."}

    # Store employee details
    employee = {
        "id": emp_id,
        "name": name,
        "department": department,
        "salary": salary
    }

    employees.append(employee)

    return {
        "success": True,
        "message": "Employee added successfully.",
        "employee": employee
    }


# 2. VIEW ALL EMPLOYEES
@mcp.tool()
def view_employees():
    """View all employee records."""

    if not employees:
        return {"success": True, "message": "No employees found.", "employees": []}

    return {
        "success": True,
        "total_employees": len(employees),
        "employees": employees
    }


# 3. SEARCH EMPLOYEE BY ID
@mcp.tool()
def search_employee(emp_id: str):
    """Search for an employee using employee ID."""

    emp_id = emp_id.strip()

    if not emp_id:
        return {"success": False, "message": "Employee ID is required."}

    for emp in employees:
        if emp["id"] == emp_id:
            return {
                "success": True,
                "message": "Employee found.",
                "employee": emp
            }

    return {"success": False, "message": "Employee not found."}


# 4. UPDATE EMPLOYEE SALARY
@mcp.tool()
def update_salary(emp_id: str, new_salary: float):
    """Update the salary of an existing employee."""

    emp_id = emp_id.strip()

    if not emp_id:
        return {"success": False, "message": "Employee ID is required."}

    if new_salary <= 0:
        return {"success": False, "message": "Salary must be greater than zero."}

    for emp in employees:
        if emp["id"] == emp_id:
            old_salary = emp["salary"]
            emp["salary"] = new_salary

            return {
                "success": True,
                "message": "Salary updated successfully.",
                "old_salary": old_salary,
                "new_salary": new_salary
            }

    return {"success": False, "message": "Employee not found."}


# 5. DELETE EMPLOYEE
@mcp.tool()
def delete_employee(emp_id: str):
    """Delete an employee using employee ID."""

    emp_id = emp_id.strip()

    if not emp_id:
        return {"success": False, "message": "Employee ID is required."}

    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)

            return {
                "success": True,
                "message": "Employee deleted successfully.",
                "deleted_employee": emp
            }

    return {"success": False, "message": "Employee not found."}


# START MCP SERVER
if __name__ == "__main__":
    mcp.run()

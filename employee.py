import sqlite3

class EmployeeManagementSystem:
    def __init__(self):
        self.conn = sqlite3.connect("employee.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees(
            emp_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            department TEXT,
            designation TEXT,
            salary REAL
        )
        """)

        self.conn.commit()

    # Add Employee
    def add_employee(self):
        print("\n----- Add Employee -----")

        name = input("Enter Employee Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        designation = input("Enter Designation: ")
        salary = float(input("Enter Salary: "))

        self.cursor.execute("""
        INSERT INTO employees(name, age, department, designation, salary)
        VALUES (?, ?, ?, ?, ?)
        """, (name, age, department, designation, salary))

        self.conn.commit()

        print("\nEmployee Added Successfully!")

    # View Employees
    def view_employees(self):
        print("\n----- Employee List -----")

        self.cursor.execute("SELECT * FROM employees")
        rows = self.cursor.fetchall()

        if len(rows) == 0:
            print("No Employees Found.")
            return

        print("-" * 80)
        print("ID\tName\tAge\tDepartment\tDesignation\tSalary")
        print("-" * 80)

        for row in rows:
            print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t\t{row[4]}\t\t{row[5]}")

    # Search Employee
    def search_employee(self):
        emp_id = int(input("\nEnter Employee ID: "))

        self.cursor.execute(
            "SELECT * FROM employees WHERE emp_id=?",
            (emp_id,)
        )

        employee = self.cursor.fetchone()

        if employee:
            print("\nEmployee Found")
            print("-------------------------")
            print("Employee ID :", employee[0])
            print("Name        :", employee[1])
            print("Age         :", employee[2])
            print("Department  :", employee[3])
            print("Designation :", employee[4])
            print("Salary      :", employee[5])
        else:
            print("Employee Not Found!")

    # Update Employee
    def update_employee(self):
        emp_id = int(input("\nEnter Employee ID: "))

        self.cursor.execute(
            "SELECT * FROM employees WHERE emp_id=?",
            (emp_id,)
        )

        employee = self.cursor.fetchone()

        if employee is None:
            print("Employee Not Found!")
            return

        print("\nEnter New Details")

        name = input("Name: ")
        age = int(input("Age: "))
        department = input("Department: ")
        designation = input("Designation: ")
        salary = float(input("Salary: "))

        self.cursor.execute("""
        UPDATE employees
        SET name=?, age=?, department=?, designation=?, salary=?
        WHERE emp_id=?
        """, (name, age, department, designation, salary, emp_id))

        self.conn.commit()

        print("\nEmployee Updated Successfully!")

    # Delete Employee
    def delete_employee(self):
        emp_id = int(input("\nEnter Employee ID: "))

        self.cursor.execute(
            "SELECT * FROM employees WHERE emp_id=?",
            (emp_id,)
        )

        employee = self.cursor.fetchone()

        if employee is None:
            print("Employee Not Found!")
            return

        self.cursor.execute(
            "DELETE FROM employees WHERE emp_id=?",
            (emp_id,)
        )

        self.conn.commit()

        print("Employee Deleted Successfully!")

    def close(self):
        self.conn.close()


def main():
    system = EmployeeManagementSystem()

    while True:

        print("\n")
        print("=" * 40)
        print(" EMPLOYEE RESOURCE MANAGEMENT SYSTEM ")
        print("=" * 40)
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            system.add_employee()

        elif choice == "2":
            system.view_employees()

        elif choice == "3":
            system.search_employee()

        elif choice == "4":
            system.update_employee()

        elif choice == "5":
            system.delete_employee()

        elif choice == "6":
            system.close()
            print("\nThank You!")
            break

        else:
            print("\nInvalid Choice!")


if __name__ == "__main__":
    main()
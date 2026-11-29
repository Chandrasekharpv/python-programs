
print("===== EMPLOYEE MANAGEMENT SYSTEM =====")

print("1. Add Employee")
print("2. View Employee")
print("3. Update Employee")
print("4. Delete Employee")
print("5. Exit")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        name = input("Enter employee name: ")
        employee_id = input("Enter employee ID: ")
        salary = float(input("Enter employee salary: "))

        print("\nEmployee Added Successfully")
        print("Name:", name)
        print("Employee ID:", employee_id)
        print("Salary:", salary)

    case 2:
        print("Employee Details")
        print("Name: RahulSharma")
        print("Employee ID: EMP101")
        print("Salary: Rs. 25000")

    case 3:
        print("Employee Details Updated Successfully")

    case 4:
        print("Employee Deleted Successfully")

    case 5:
        print("Thank you for using the system")

    case _:
        print("Invalid choice. Please try again.")

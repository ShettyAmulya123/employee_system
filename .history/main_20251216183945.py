# main.py

from payroll.employee import FullTimeEmployee, ContractEmployee
from payroll.payroll import Payroll
from attendance.attendance import Attendance

employees = {}   # emp_id : employee_object
attendance = Attendance()
payroll = Payroll()

while True:
    print("\n====== Employee Payroll & Attendance System ======")
    print("1. Add Full-Time Employee")
    print("2. Add Contract Employee")
    print("3. Mark Attendance")
    print("4. Generate Payslip")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            salary = float(input("Enter Monthly Salary: "))
            employees[emp_id] = FullTimeEmployee(emp_id, name, salary)
            print("Full-Time Employee Added Successfully")

        elif choice == "2":
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Name: ")
            rate = float(input("Enter Hourly Rate: "))
            employees[emp_id] = ContractEmployee(emp_id, name, rate, hwork)
            hwork= int(input("Enter Hourly Rate: "))
            employees[emp_id] = ContractEmployee(emp_id, name, rate, hwork)
            print("Contract Employee Added Successfully")

        elif choice == "3":
            emp_id = int(input("Enter Employee ID: "))
            if emp_id not in employees:
                raise ValueError("Employee does not exist")
            days = int(input("Enter Days Present: "))
            attendance.mark_attendance(emp_id, days)
            print("Attendance Recorded Successfully")

        elif choice == "4":
            emp_id = int(input("Enter Employee ID: "))
            if emp_id not in employees:
                raise ValueError("Employee does not exist")

            emp = employees[emp_id]
            days = attendance.get_attendance(emp_id)
            salary = payroll.calculate_salary(emp, days)

            print("\n---------- PAYSLIP ----------")
            emp.display_details()
            print("Attendance Days :", days)
            print("Net Salary      : ₹", salary)
            print("-----------------------------")

        elif choice == "5":
            print("Program Terminated Successfully")
            break

        else:
            print("Invalid Choice")

    except Exception as e:
        print("Error:", e)

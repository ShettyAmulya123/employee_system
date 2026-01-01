# payroll/employee.py

class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def display_details(self):
        print("Employee ID   :", self.emp_id)
        print("Employee Name :", self.name)


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, basic_salary):
        super().__init__(emp_id, name)
        self.basic_salary = basic_salary


class ContractEmployee(Employee):
    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

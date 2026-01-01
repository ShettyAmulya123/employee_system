# payroll/payroll.py

class Payroll:
    def calculate_salary(self, employee, attendance_days):

        # FULL-TIME EMPLOYEE
        if hasattr(employee, "basic_salary"):
            salary = employee.basic_salary

            # Deduction based on attendance
            if attendance_days < 20:
                salary -= 2000

            bonus = 2000
            tax = salary * 0.10
            net_salary = salary + bonus - tax

        # CONTRACT EMPLOYEE
        else:
            # Attendance-based calculation
            daily_hours = 8
            salary = employee.hourly_rate * attendance_days * daily_hours
            tax = salary * 0.05
            net_salary = salary - tax

        return net_salary

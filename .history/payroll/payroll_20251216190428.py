# payroll/payroll.py

class Payroll:
    def calculate_salary(self, employee, attendance_days):

        TOTAL_WORKING_DAYS = 30

        # -------- FULL-TIME (PERMANENT) EMPLOYEE --------
        if hasattr(employee, "monthly_salary"):
            monthly_salary = employee.monthly_salary
            per_day_salary = monthly_salary / TOTAL_WORKING_DAYS

            # Deduction for absent days
            absent_days = TOTAL_WORKING_DAYS - attendance_days
            deduction = per_day_salary * absent_days if absent_days > 0 else 0

            # Bonus: one-day salary for EACH extra day after 25
            if attendance_days > 25:
                bonus = (attendance_days - 25) * per_day_salary
            else:
                bonus = 0

            # Tax (10%)
            tax = monthly_salary * 0.10

            net_salary = monthly_salary - deduction + bonus - tax

        # -------- CONTRACT EMPLOYEE --------
        else:
            per_day_salary = employee.per_day_salary

            # Attendance-based salary
            salary = per_day_salary * attendance_days

            # Bonus: one-day salary for EACH extra day after 25
            if attendance_days > 25:
                bonus = (attendance_days - 25) * per_day_salary
            else:
                bonus = 0

            # Tax (5%)
            tax = salary * 0.05

            net_salary = salary + bonus - tax

        return round(net_salary, 2)

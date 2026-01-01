# attendance/attendance.py

class Attendance:
    def __init__(self):
        self.records = {}   # emp_id : days_present

    def mark_attendance(self, emp_id, days_present):
        if days_present < 0 or days_present > 30:
            raise ValueError("Attendance must be between 0 and 30 days")
        self.records[emp_id] = days_present

    def get_attendance(self, emp_id):
        return self.records.get(emp_id, 0)

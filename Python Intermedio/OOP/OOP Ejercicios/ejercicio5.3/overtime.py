class overtime:
    # It calculates the overtime hours worked.
    def __init__(self, overtime_hours, overtime_rate):
        self.overtime_hours = overtime_hours
        self.overtime_rate = overtime_rate

    def calculate_overtime(self):
        return self.overtime_hours * self.overtime_rate
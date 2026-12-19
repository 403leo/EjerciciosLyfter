from employee import employee
from overtime import overtime

# Multiple inheritcance
class payroll(employee, overtime):
    def __init__(self, name, employee_id, salary, overtime_hours, overtime_rate):

        employee.__init__(self, name, employee_id, salary)
        overtime.__init__(self, overtime_hours, overtime_rate)

    def calculate_total_payroll_payment(self):
        base_salary = self.calculate_salary()
        overtime_pay = self.calculate_overtime()

        return base_salary + overtime_pay



# Creating an object
employee1 = payroll(
    "Leonardo",
    101,
    650000,
    10,
    5000
)

employee1.show_employee()

print("Base salary:", employee1.calculate_salary())
print("Overtime payment:", employee1.calculate_overtime())
print("Total payment:", employee1.calculate_total_payroll_payment())
class employee:
    # Information about the employee
    def __init__(self, name, employee_id, monthly_salary):
        self.name = name
        self.employee_id = employee_id
        self.monthly_salary = monthly_salary


    def calculate_salary(self):
        return self.monthly_salary

    def show_employee(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Employee Salary: {self.monthly_salary}")
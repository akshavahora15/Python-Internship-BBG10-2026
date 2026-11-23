class Employee:
    def calculate_salary(self):
        return 50000  # base salary

class Developer(Employee):
    def calculate_salary(self):
        base = super().calculate_salary()
        return base + 10000  # bonus

class Designer(Employee):
    def calculate_salary(self):
        base = super().calculate_salary()
        return base + 8000  # bonus

dev = Developer()
des = Designer()

print("Developer Salary:", dev.calculate_salary())
print("Designer Salary:", des.calculate_salary())
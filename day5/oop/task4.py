class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, new_salary):
        if new_salary > self.__salary:
            self.__salary = new_salary
            print(f"Salary updated to {new_salary}")
        else:
            print("Error: Salary can only increase, not decrease")

emp = Employee("Rahul", 50000)
print(emp.get_salary())

emp.set_salary(60000) # Valid - will increase
emp.set_salary(40000) # Invalid - will not decrease
print(emp.get_salary())
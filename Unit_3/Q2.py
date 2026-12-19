class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.name, self.department, self.calculate_salary())


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = self.base_salary * 0.20
        da = self.base_salary * 0.10
        bonus = 2000
        return self.base_salary + hra + da + bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = [
    FullTimeEmployee(1, "Amit", "IT", 30000),
    PartTimeEmployee(2, "Riya", "HR", 200, 80),
    Intern(3, "Raj", "IT", 10000, 90)
]

total = 0

print("MONTHLY PAYROLL REPORT")

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total Expenditure:", total)

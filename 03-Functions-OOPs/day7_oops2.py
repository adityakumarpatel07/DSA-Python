class Employee:
    company_name = "Adya Tech"

    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def give_raise(self, amount):
        if amount > 0:
            self.__salary += amount

        else:
            return "Invalid raise amount!"

    def calculate_bonus(self):
        return self.get_salary() * 0.10

    def __str__(self):
        return f"ID: {self.emp_id} | Name: {self.name} | Company: {Employee.company_name}"



class Developer(Employee):
    def __init__(self, name, emp_id, salary, language):
        super().__init__(name, emp_id, salary)
        self.language = language

    def write_code(self):
        return f"{self.name}, {self.language} mein code likh raha hai."

    def calculate_bonus(self):
        return self.get_salary() * 0.15

class Manager(Employee):
    def __init__(self, name, emp_id, salary, team_size):
        super().__init__(name, emp_id, salary)
        self.team_size = team_size

    def conduct_meeting(self):
        return f"{self.name} {self.team_size} logon ke sath meeting le rahe hain."

    def calculate_bonus(self):
        return self.get_salary() * 0.20


dev = Developer("Aditya", "101", 100000, "Python")
mgr = Manager("Rahul", "01", 200000, 10)
print(dev)
print(mgr)
dev.give_raise(10000)
mgr.give_raise(20000) 
print([dev.get_salary(), mgr.get_salary()])

employees = [dev, mgr]
for emp in employees:
    print(f'Name: {emp.name} | Salary: {emp.get_salary()} |  Bonus: {emp.calculate_bonus()}')

print(dev.write_code())
print(mgr.conduct_meeting())
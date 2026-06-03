class Employee:
    def __init__(self, name, age, gender, position, salary):
        self.name = name
        self.age = age
        self.gender = gender
        self.position = position
        self.salary = salary

    def check_salary(self):
        print(self.name + "'s salary is: $" + str(self.salary))

    def check_bio(self):
        print("Employees name is: " + self.name +" the age of the employee is: " + str(self.age) +" the gender of the employee is: " + self.gender)


class Manager(Employee):
    def __init__(self, name, age, gender, position, salary):
        Employee.__init__(self, name, age, gender, position, salary)

    def change_salary(self, employee, new_salary):
        employee.salary = new_salary
        print(employee.name + "'s salary has been updated to $" + str(new_salary))

    def promote_employee(self, employee, new_position):
        employee.position = new_position
        print(employee.name + " has been promoted to " + new_position)


employee_1 = Employee("Sam", 34, "M", "Sr Accountant", 10000)
manager_1 = Manager("Alice", 40, "F", "Finance Manager", 20000)

employee_1.check_salary()
manager_1.change_salary(employee_1, 12000)
manager_1.promote_employee(employee_1, "Lead Accountant")
employee_1.check_bio()

class Employee:            #class keyword and class name
    def __init__(self, name, emp_id, department):
        self.name = name 
        self.emp_id = emp_id
        self.department = department

employee1 = Employee("Arun", 101, "IT")
employee2 = Employee("Idha", 102, "CORE")
employee3 = Employee("Priya", 103, "CIVIL")

print(employee1.name)
print(employee2.name)
print(employee3.name)

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        super().sound()          #goes to the parent class and executes the sound method 
        print("Dog barks")

dog1 = Dog()
dog1.sound()




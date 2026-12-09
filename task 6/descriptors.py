class Age:

    def __get__(self, instance, owner):
        return instance._age

    def __set__(self, instance, value):
        if value < 0:
            print("Age cannot be negative!")
        else:
            instance._age = value


class Employee:

    age = Age()


emp = Employee()

emp.age = 25
print(emp.age)

emp.age = -10
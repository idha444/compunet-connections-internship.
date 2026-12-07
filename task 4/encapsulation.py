class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):              #getter method
        return self.__balance    

    def set_balance(self, amount):      #setter method

        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")


account1 = BankAccount(10000)

print(account1.get_balance())

account1.set_balance(15000)

print(account1.get_balance())

account1.set_balance(-5000)

#public
class Student:
    def __init__(self):
        self.name ="Idha"
student1 = Student()
print(student1.name)

#protected
class Students:
    def __init__(self):
        self._marks = 90
student11 = Students()
print(student11._marks)

#private
class Studentss:
    def __init__(self):
        self.__marks = 78
student111 = Studentss()
print(student111.__marks)

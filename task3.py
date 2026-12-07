#data structures
#list, used to store multiple values in a single variable.
students = ["Idha", "Sanj", "Lok", "Roja", "Balaji"]
print(students)
print(type(students))
students.append("Haha")
print(students)

#tuple, once a tuple is created, you cannot modify its elements.
numbers = (1, 2, 3)
print(numbers)
print(type(numbers))

#set, used to store unique values.
number_set = {1, 2, 3, 4, 5}
print(number_set)
print(type(number_set))

#dictionary, stores information in key-value pairs.
details = {
    "name": "Idha",
    "age": 19,
    "dept": "CSE"
}
print(details)

print(details["name"])
print(details["age"])
details["course"] = "java"  #inserting key value pair
print(details)

details.pop("dept")  #deleting
print(details)

#functions

def calculate_salary(basic_salary, bonus):
    total_salary = basic_salary + bonus
    return total_salary
print(calculate_salary(30000, 5000))
print(calculate_salary(40000, 6000))


def greet():
    print("Welcome to Python")
greet()

#parameter = name, argument = Idha
def greet(name):
    print("Hello", name)

greet("Idha")

#positional arguments
def employee_details(name, age):
    print("Name:", name)
    print("Age:", age)

employee_details("Idha", 19)

#keyword arguments
def employee_details(name, age):
    print("Name:", name)
    print("Age:", age)

employee_details(age = 19, name ="Idha")

#default arguments
def greet(name="Guest"):
    print("Welcome", name)

greet()
greet("Idha")

#local variable
def calculate():
    salary = 30000
    print(salary)


calculate()

#global variable
company_name = "ABC Technologies"


def display_company():
    print(company_name)


display_company()

#anonymous functions (lambda functions)
square = lambda number: number * number

print(square(5))

add = lambda a, b: a + b

print(add(10, 20))

#recursion (factorial)
def factorial(number):
    if number == 1:
        return 1      #base condition (to stop function from calling itself)

    return number * factorial(number - 1)    #recursive call (to keep calling itself with a smaller input)


print(factorial(5))

#type
name = "Arun"
age = 21

print(type(name))
print(type(age))

#id
a = [10, 20]
b = a

print(id(a) == id(b))

#range
for number in range(1,6):
    print(number)

#enumerate
students = ["I", "D", "H"]

for index, name in enumerate(students):
    print(index, name)

#zip
names = ["Arun", "Priya", "Rahul"]
salaries = [30000, 40000, 35000]

result = zip(names, salaries)

print(list(result))

#map
numbers = [1, 2, 3, 4, 5]

result = map(lambda number: number * 2, numbers)

print(list(result))

#filter
numbers = [1, 2, 3, 4, 5, 6]

result = filter(lambda number: number % 2 == 0, numbers)

print(list(result))

#reduce
from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)


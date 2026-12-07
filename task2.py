#integer, a whole number without a decimal point.
age = 21
quantity = 100
temperature = -5
print(age)
print(quantity)
print(temperature)

#float, represents a number with a decimal point.
price = 99.5
percentage = 86.7
print (price)
print (percentage)

#complex, contains a real part and an imaginary part.
number = 3 + 6j
print(number)
print(type(number))

#string, a sequence of characters enclosed in quotation marks.
student_name = "idha"
course = "Python"
print(student_name)
print(course)

#concatenation, joining two or more strings.
first_name = "Idha"
last_name = "Kumar"
full_name = first_name + " " + last_name
print(full_name)

#repetition
word = "Hello! "
print(word * 3)

#string indexing, each character in a string has an index position starting from zero.
language = "I'm going to excel."
print(language[0])
print(language[1])
print(language[2])
print(language[5])

#string slicing, extracting a part of a string.
print(language[0:3])
print(language[3:9])
print(language[4:8])
print(language[0:19])

#string methods
name = "python programming"

print(name.upper())
print(name.lower())
print(name.title())
print(name.capitalize())
print(len(name))

#boolean, has only two possible values:
is_employee = True
is_unemployed = False
print(is_employee)
print(is_unemployed)
print(type(is_employee))

age = 28
is_eligible = age >= 18
print(is_eligible)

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

#range, generates a sequence of integers, commonly used in loops.
numbers = range(3,9)
print(list(numbers))
print(tuple(numbers))

#none
result = None
print(result)
print(type(result))

#user input
name = input("Enter the name: ")
print("Welcome", name)

#conditions

#if
age = 20
if age >= 18:
    print("Adult")

#if else
marks = 25
if marks >= 50:
    print("Pass")
else:
    print("Fail")

#if elif else
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")

#nested if
if is_active:
    if has_cred:
        print("granted")
    else:
        print("not granted")
else:
    print("not active")

#conditional expression, a simple if-else statement in one line.
age = 20
result = "Adult" if age >= 18 else "Minor"
print(result)

#match-case
day = 2
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid day")

#comprehensions

#list comprehension
squares = []

for number in range(1,6):
    squares.append(number ** 2)

print(squares)

#dict comprehension
squares_1 = {
    number: number ** 2
    for number in range(1,6)
}
print(squares_1)

#set comprehension
numbers = [1, 2, 2, 3, 3, 4, 5]

unique_numbers = {
    number for number in numbers
}

print(unique_numbers)

#generator expression
squares_2 = (number ** 2 for number in range(1,6))

print(next(squares_2))
print(next(squares_2))
print(next(squares_2))
print(next(squares_2))


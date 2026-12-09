# Task 6 - Typing in Python

# 1. Type hints for variables
name: str = "Rahul"
age: int = 22
salary: float = 25000.50
is_active: bool = True

print("EMPLOYEE DETAILS")
print("Name:", name)
print("Age:", age)
print("Salary:", salary)
print("Active:", is_active)


# 2. Type hints in a function
def calculate_total(a: int, b: int) -> int:
    return a + b


result: int = calculate_total(10, 20)
print("\nTotal:", result)


# 3. Function with string parameters
def greet(name: str) -> str:
    return "Hello, " + name


print(greet("Rahul"))


# 4. Type hints with lists
marks: list[int] = [85, 90, 95]

def calculate_average(marks: list[int]) -> float:
    return sum(marks) / len(marks)


average: float = calculate_average(marks)
print("Average marks:", average)


# 5. Optional value
def employee_department(department: str | None = None) -> str:
    if department is None:
        return "Department not assigned"
    return department


print(employee_department("Python"))
print(employee_department())

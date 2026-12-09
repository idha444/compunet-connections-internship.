def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello! Welcome to Python.")


greet()

import time

def calculate_time(func):

    def wrapper():
        start = time.time()

        func()

        end = time.time()

        print("Execution time:", end - start, "seconds")

    return wrapper


@calculate_time
def greet():
    time.sleep(2)
    print("Hello! Welcome to Python.")


greet()
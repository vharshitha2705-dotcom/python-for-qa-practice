
# Functions - reusable blocks of code that perform a specific task.
# The def keyword is used to define a function.
# A function can accept parameters and return a value.

# 1. Function without parameters and without return
def greet():
    print("Good Morning")

greet()


# 2. Function without parameters but with return
def greeting():
    return "Good Evening"

print(greeting())


# 3. Function with parameters and return
def add(num1, num2):
    return num1 + num2

print(add(2, 4))
print(add(20, 40))


# 4. Function with default parameters
def welcome(name="User"):
    return f"Welcome, {name}"

print(welcome())
print(welcome("Harshitha"))


# 5. Function with multiple parameters
def calculate_total(price, quantity):
    return price * quantity

print(calculate_total(100, 3))


# 6. Function with conditional statements
def check_status(status_code):
    if 200 <= status_code < 300:
        return "Success"
    elif 400 <= status_code < 600:
        return "Failure"
    else:
        return "Other"

print(check_status(200))
print(check_status(404))

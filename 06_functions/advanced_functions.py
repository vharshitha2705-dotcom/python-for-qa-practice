# ==========================================================
# 1. POSITIONAL ARGUMENTS
# ==========================================================

# Arguments are assigned based on their position.
# The number and order of arguments must match the parameters.

def student_details(name, age, qualification, location):
    print("Name:", name)
    print("Age:", age)
    print("Qualification:", qualification)
    print("Location:", location)


# Function call using positional arguments
student_details("Harshitha", 25, "B.Tech", "Hyderabad")


# ==========================================================
# 2. KEYWORD ARGUMENTS
# ==========================================================

# Arguments are passed using parameter names.
# The order of arguments does not matter.

student_details(
    age=23,
    name="Harshi",
    location="Guntur",
    qualification="M.Tech"
)


# ==========================================================
# 3. COMBINING POSITIONAL AND KEYWORD ARGUMENTS
# ==========================================================

# Positional arguments must come before keyword arguments.
# All required parameters must receive values.

def test_case_details(test_case_id, test_case_name, status, tester_id):
    print("\nTest Case ID:", test_case_id)
    print("Test Case Name:", test_case_name)
    print("Status:", status)
    print("Tester ID:", tester_id)


# Only positional arguments
test_case_details(
    "LOGIN_001",
    "Verify login with valid credentials",
    "Pass",
    "Tester_003"
)

# Only keyword arguments
test_case_details(
    test_case_name="Verify login with invalid credentials",
    status="Pass",
    test_case_id="LOGIN_002",
    tester_id="Tester_006"
)

# Combining positional and keyword arguments
test_case_details(
    "LOGIN_003",
    tester_id="Tester_008",
    status="Pass",
    test_case_name="Verify login with blank credentials"
)


# ==========================================================
# 4. REUSING FUNCTIONS WITH DIFFERENT ARGUMENTS
# ==========================================================

def calculate(a, b, c):
    return a + b * c


print("\nCalculation using positional arguments:")
print(calculate(2, 3, 4))

print("\nCalculation using keyword arguments:")
print(calculate(c=4, a=2, b=3))

print("\nCalculation using combined arguments:")
print(calculate(2, c=4, b=3))


# ==========================================================
# 5. DEFAULT PARAMETERS
# ==========================================================

# Default parameters provide predefined values.
# If an argument is not passed, the default value is used.
# A provided argument overrides the default value.


# Example 1: Employee Details

def employee_details(name, role="QA Engineer"):
    print("\nEmployee Details")
    print("Name:", name)
    print("Role:", role)


# Using the default role
employee_details("John")

# Overriding the default role
employee_details("Alex", "Developer")


# Example 2: Validate API Response Time

# Default threshold is 2 seconds.
# Response time within or equal to the threshold is acceptable.

def validate_response_time(response_time, threshold=2):

    if response_time <= threshold:
        return "Acceptable"
    else:
        return "Slow Response"


# Using the default threshold
print("\nAPI Response Time Validation:")
print(validate_response_time(1.78))
print(validate_response_time(3.78))
print(validate_response_time(2))

# Overriding the default threshold
print(validate_response_time(2.5, 3))


# Example 3: Browser Details

def browser_details(browser="Chrome", environment="QA"):
    print("\nBrowser:", browser)
    print("Environment:", environment)


# Using both default values
browser_details()

# Overriding only the environment
browser_details(environment="UAT")

# Overriding both default values
browser_details("Firefox", "SIT")


# ==========================================================
# 6. *ARGS - VARIABLE-LENGTH POSITIONAL ARGUMENTS
# ==========================================================

# *args allows a function to accept any number of positional arguments. Python collects them into a tuple.


# Example 1: Calculate Total

def calculate_total(*numbers):

    print("\nReceived Numbers:", numbers)
    print("Total:", sum(numbers))


calculate_total(10, 20)
calculate_total(10, 20, 30)
calculate_total(10, 20, 30, 40)


# Example 2: Calculate Average API Response Time

def calculate_average_response_time(*response_times):

    if len(response_times) == 0:
        return "No response times provided"

    average = sum(response_times) / len(response_times)

    return round(average, 2)


print("\nAverage API Response Time:")
print(calculate_average_response_time(1.2, 1.5, 2.0))
print(calculate_average_response_time(0.8, 1.1, 1.4, 1.7))
print(calculate_average_response_time())


# Example 3: Count Test Execution Results

def count_test_results(*results):

    passed = results.count("Pass")
    failed = results.count("Fail")
    blocked = results.count("Blocked")

    print("\nTest Execution Summary")
    print("Total Test Cases:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Blocked:", blocked)


count_test_results(
    "Pass", "Fail", "Pass", "Pass",
    "Fail", "Blocked", "Pass"
)


# Example 4: Find Maximum API Response Time

def find_max_response_time(*response_times):

    if len(response_times) == 0:
        return "No response times provided"

    return max(response_times)


print("\nMaximum API Response Time:")
print(find_max_response_time(1.2, 2.5, 1.8, 3.1))
print(find_max_response_time())


# Example 5: Unpacking a List using *

response_times = [1.2, 1.5, 2.0, 2.8]

# * unpacks the list into individual positional arguments.

print("\nUnpacking List:")
print(calculate_average_response_time(*response_times))


# ==========================================================
# 7. **KWARGS - VARIABLE-LENGTH KEYWORD ARGUMENTS
# ==========================================================

# **kwargs allows a function to accept any number of keyword arguments. Python collects them into a dictionary.


# Example 1: Employee Details

def display_employee_details(**details):

    print("\nEmployee Details")

    for key, value in details.items():
        print(key.capitalize(), ":", value)


display_employee_details(
    name="John",
    role="QA Engineer"
)

display_employee_details(
    name="Alex",
    role="Developer",
    experience="3 years",
    location="Hyderabad"
)


# Example 2: API Request Details

def api_request_details(**request):

    print("\nAPI Request Details")

    for key, value in request.items():
        print(key.replace("_", " ").title(), ":", value)


api_request_details(
    http_method="GET",
    endpoint="/books",
    status_code=200,
    response_time=1.8,
    environment="QA"
)


# Example 3: Test Execution Summary

def test_execution_summary(**results):

    print("\nTest Execution Summary")

    total = sum(results.values())

    for key, value in results.items():
        print(key.capitalize(), ":", value)

    print("Total Test Cases:", total)


test_execution_summary(
    passed=10,
    failed=2,
    blocked=1
)


# Example 4: Calculate Test Pass Percentage

def calculate_pass_percentage(**results):

    total = sum(results.values())

    if total == 0:
        return "No test cases executed"

    passed = results.get("passed", 0)

    percentage = (passed / total) * 100

    return round(percentage, 2)


print("\nTest Pass Percentage:")

print(
    calculate_pass_percentage(
        passed=10,
        failed=2,
        blocked=1
    ), "%"
)


# ==========================================================
# 8. LOCAL AND GLOBAL SCOPE
# ==========================================================

# Scope defines where a variable can be accessed and used within a Python program.

# 8.1 LOCAL VARIABLES

# Variables declared inside a function are local variables.
# They can be accessed only within that function.

def display_local_employee_details():

    employee_name = "Harshitha"
    role = "QA Engineer"

    print("\nLocal Employee Details")
    print("Name:", employee_name)
    print("Role:", role)


display_local_employee_details()

# Local variables cannot be accessed outside the function.
# print(employee_name)  # NameError


# 8.2 GLOBAL VARIABLES

# Variables declared outside functions are global variables.
# They can be accessed inside and outside functions.

company_name = "Covalense Digital Solutions"
department = "Quality Assurance"


def company_details():

    print("\nCompany Details")
    print("Company:", company_name)
    print("Department:", department)


company_details()

print("Accessing Global Variable:", company_name)


# 8.3 GLOBAL KEYWORD

# The global keyword allows us to modify a global variable from inside a function.

total_tests = 0


def execute_test():

    global total_tests

    total_tests += 1

    print("Test Executed:", total_tests)


print("\nTest Execution Counter:")

execute_test()
execute_test()
execute_test()

print("Total Tests Executed:", total_tests)


# 8.4 LOCAL AND GLOBAL VARIABLES WITH THE SAME NAME

# A local variable can have the same name as a global variable.
# The local variable takes priority inside the function.
# The global variable remains unchanged.

test_status = "Not Executed"


def update_test_status():

    test_status = "Passed"  # Local variable

    print("\nLocal Test Status:", test_status)


update_test_status()

print("Global Test Status:", test_status)


# 8.5 ACCESSING GLOBAL VARIABLES IN QA VALIDATION

# Global response time threshold.

threshold = 2


def validate_api_response_time(response_time):

    # response_time is a local parameter.
    # threshold is accessed from the global scope.

    if response_time <= threshold:
        return "Acceptable"
    else:
        return "Slow Response"


print("\nAPI Response Time Validation:")

print("Response Time 1.5:", validate_api_response_time(1.5))
print("Response Time 2.0:", validate_api_response_time(2.0))
print("Response Time 3.5:", validate_api_response_time(3.5))


# 8.6 MODIFYING A GLOBAL VARIABLE

def update_response_threshold(new_threshold):

    global threshold

    threshold = new_threshold

    print("\nUpdated Response Time Threshold:", threshold)


update_response_threshold(3)

print("Response Time 2.5:", validate_api_response_time(2.5))


# ==========================================================
# 9. LAMBDA FUNCTIONS
# ==========================================================

# Lambda functions are small anonymous functions.
# They allow us to write functions in a single expression.
# Syntax:
# lambda arguments: expression
# The result is returned automatically.


# Example 1: Square of a Number

# Normal function:
# def square(number):
#     return number * number

# Equivalent lambda function:

square_of_number = lambda number: number * number

print("\nSquare of a Number:")
print(square_of_number(4))
print(square_of_number(8))


# Example 2: Validate HTTP Status Code

# Returns Success for 2xx status codes.
# Returns Failure for other status codes.

validate_http_status = lambda status_code: (
    "Success" if 200 <= status_code < 300 else "Failure"
)

print("\nHTTP Status Validation:")
print(validate_http_status(200))
print(validate_http_status(201))
print(validate_http_status(404))
print(validate_http_status(500))


# Example 3: Find the Largest of Two Numbers

largest_number = lambda a, b: a if a >= b else b

print("\nLargest Number:")
print(largest_number(2, 4))
print(largest_number(40, 20))
print(largest_number(10, 10))


# Example 4: Calculate API Response Time

# Calculate the difference between end time and start time.

calculate_response_time = lambda start_time, end_time: round(
    end_time - start_time, 2
)

print("\nAPI Response Time:")
print(calculate_response_time(10.5, 12.8))
print(calculate_response_time(5.2, 7.6))


# Example 5: Check Test Execution Status

check_test_status = lambda status: (
    "Test Passed" if status == "Pass" else "Test Failed"
)

print("\nTest Execution Status:")
print(check_test_status("Pass"))
print(check_test_status("Fail"))


# Example 6: Sort API Response Times

response_times_for_sorting = [2.5, 1.2, 3.8, 0.9, 1.7]

# sorted() returns a new sorted list.
# No lambda is required when sorting numbers directly.

sorted_response_times = sorted(response_times_for_sorting)

print("\nSorted API Response Times:")
print(sorted_response_times)


# ==========================================================
# 10. RECURSION
# ==========================================================

# Recursion is a technique where a function calls itself.
#
# Every recursive function should have:
# 1. Base condition - stops the recursive calls.
# 2. Recursive call - calls the same function again.


# Example 1: Factorial using Recursion

# Factorial of 5 = 5 * 4 * 3 * 2 * 1 = 120.

def factorial(number):

    # Handle invalid negative input.
    if number < 0:
        return "Factorial is not defined for negative numbers"

    # Base condition.
    if number == 0 or number == 1:
        return 1

    # Recursive call.
    return number * factorial(number - 1)


print("\nFactorial using Recursion:")
print(factorial(5))
print(factorial(4))
print(factorial(0))
print(factorial(-2))


# Example 2: Sum of Numbers using Recursion

# Calculate the sum from 1 to the given number.

def calculate_sum(number):

    if number < 0:
        return "Please provide a non-negative number"

    # Base condition.
    if number == 0:
        return 0

    # Recursive call.
    return number + calculate_sum(number - 1)


print("\nSum of Numbers using Recursion:")
print(calculate_sum(5))
print(calculate_sum(10))
print(calculate_sum(0))


# Example 3: Count Passed Test Cases using Recursion

def count_passed_tests(results):

    # Base condition: no results remain.
    if len(results) == 0:
        return 0

    # Check the first test result.
    current_count = 1 if results[0] == "Pass" else 0

    # Process the remaining test results recursively.
    return current_count + count_passed_tests(results[1:])


test_results = ["Pass", "Fail", "Pass", "Blocked", "Pass"]

print("\nPassed Test Cases:", count_passed_tests(test_results))


# Example 4: Count Failed Test Cases using Recursion

def count_failed_tests(results):

    # Base condition.
    if len(results) == 0:
        return 0

    # Check the first test result.
    current_count = 1 if results[0] == "Fail" else 0

    # Process the remaining test results recursively.
    return current_count + count_failed_tests(results[1:])


print("Failed Test Cases:", count_failed_tests(test_results))

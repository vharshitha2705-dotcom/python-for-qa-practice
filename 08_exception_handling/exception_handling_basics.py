# PYTHON EXCEPTION HANDLING - BASICS

# Exception handling prevents a program from terminating
# unexpectedly when runtime errors occur.

# try:
# Contains code that might raise an exception.

# except:
# Handles the exception if it occurs.


# ==========================================================
# SCENARIO 1: DIVISION BY ZERO VALIDATION
# ==========================================================

print("\n========== DIVISION VALIDATION ==========")

numerator = 100
denominator = 0

try:
    result = numerator / denominator
    print("Division Result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

print("Division Validation Completed.")


# ==========================================================
# SCENARIO 2: API RESPONSE DATA VALIDATION
# ==========================================================

api_response = {
    "user_id": 101,
    "name": "Harshitha",
    "age": "25"
}

print("\n========== API RESPONSE VALIDATION ==========")

try:
    user_id = int(api_response["user_id"])
    user_name = api_response["name"]
    user_age = int(api_response["age"])

    print("User ID:", user_id)
    print("User Name:", user_name)
    print("User Age:", user_age)

except ValueError:
    print("Error: Invalid value conversion in API response.")

except KeyError:
    print("Error: Required field is missing from API response.")


# ==========================================================
# SCENARIO 3: LIST INDEX VALIDATION
# ==========================================================

print("\n========== TEST DATA VALIDATION ==========")

test_data = ["TC001", "TC002", "TC003"]

try:
    # Access a test case using its index.
    test_case_id = test_data[5]

    print("Test Case ID:", test_case_id)

except IndexError:
    print("Error: Requested test case index does not exist.")


# ==========================================================
# SCENARIO 4: API RESPONSE TIME VALIDATION
# ==========================================================

print("\n========== API RESPONSE TIME VALIDATION ==========")

response_time = "2.5"
expected_limit = 3.0

try:
    # Convert response time into a numeric value.
    response_time = float(response_time)

    # Compare response time against the expected limit.
    if response_time <= expected_limit:
        print("API Response Time: Within Expected Limit.")
    else:
        print("API Response Time: Exceeded Expected Limit.")

except ValueError:
    print("Error: Response time must contain a valid numeric value.")

print("\n========== EXCEPTION HANDLING COMPLETED ==========")
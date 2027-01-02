# PYTHON EXCEPTION HANDLING - MULTIPLE EXCEPTIONS

# A single try block can have multiple except blocks.
# Each except block handles a specific type of exception.
# Only the matching except block gets executed.


# ==========================================================
# SCENARIO 1: API RESPONSE FIELD VALIDATION
# ==========================================================

print("\n========== API RESPONSE FIELD VALIDATION ==========")

api_response = {
    "user_id": "101",
    "age": "Twenty Five"
}

try:
    user_id = int(api_response["user_id"])
    user_age = int(api_response["age"])

    print("User ID:", user_id)
    print("User Age:", user_age)

except ValueError:
    print("Error: API response contains an invalid numeric value.")

except KeyError:
    print("Error: Required API response field is missing.")


# ==========================================================
# SCENARIO 2: TEST DATA ACCESS VALIDATION
# ==========================================================

print("\n========== TEST DATA ACCESS VALIDATION ==========")

test_case_data = ["TC001", "TC002", "TC003"]

try:
    test_case_id = test_case_data[5]
    print("Test Case ID:", test_case_id)

except IndexError:
    print("Error: Test case index is outside the available range.")

except TypeError:
    print("Error: Invalid data type used for list indexing.")


# ==========================================================
# SCENARIO 3: DATABASE RESULT VALIDATION
# ==========================================================

print("\n========== DATABASE RESULT VALIDATION ==========")

database_record = {
    "order_id": 501,
    "order_amount": "1500"
}

try:
    order_id = int(database_record["order_id"])
    order_amount = float(database_record["order_amount"])

    print("Order ID:", order_id)
    print("Order Amount:", order_amount)

except KeyError:
    print("Error: Required database column is missing.")

except ValueError:
    print("Error: Database field contains an invalid numeric value.")

except TypeError:
    print("Error: Unexpected data type in database result.")


# ==========================================================
# SCENARIO 4: HANDLING MULTIPLE EXCEPTIONS TOGETHER
# ==========================================================

print("\n========== COMBINED EXCEPTION HANDLING ==========")

api_test_data = {
    "response_code": "200",
    "response_time": "1.5"
}

try:
    response_code = int(api_test_data["response_code"])
    response_time = float(api_test_data["response_time"])

    print("Response Code:", response_code)
    print("Response Time:", response_time)

except (ValueError, TypeError, KeyError) as error:
    print("API Validation Error:", error)


# ==========================================================
# SCENARIO 5: GENERIC EXCEPTION HANDLING
# ==========================================================

print("\n========== GENERIC EXCEPTION HANDLING ==========")

test_execution_data = {
    "test_case_id": "TC001",
    "execution_time": "invalid"
}

try:
    execution_time = float(test_execution_data["execution_time"])

    print("Execution Time:", execution_time)

except ValueError as error:
    print("Value Conversion Error:", error)

except Exception as error:
    # Handles other unexpected exceptions.
    print("Unexpected Error:", error)


print("\n========== MULTIPLE EXCEPTION HANDLING COMPLETED ==========")
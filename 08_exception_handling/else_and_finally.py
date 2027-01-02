# ==========================================================
# SCENARIO 1: SUCCESSFUL API RESPONSE VALIDATION USING ELSE
# ==========================================================

api_response = {
    "status_code": "200",
    "response_time": "1.5"
}

print("\n========== API RESPONSE VALIDATION ==========")

try:
    status_code = int(api_response["status_code"])
    response_time = float(api_response["response_time"])

except ValueError:
    print("Error: Invalid API response data.")

except KeyError:
    print("Error: Required API response field is missing.")

else:
    print("Status Code:", status_code)
    print("Response Time:", response_time)
    print("API Response Validation Successful.")

# ==========================================================
# SCENARIO 2: DATABASE CONNECTION CLEANUP USING FINALLY
# ==========================================================

print("\n========== DATABASE CONNECTION HANDLING ==========")

try:
    print("Establishing Database Connection...")

    connection_status = "Connected"

    print("Database Connection:", connection_status)

    # Simulate a database operation.
    print("Executing Database Query...")

except Exception as error:
    print("Database Error:", error)

finally:
    print("Database Connection Cleanup Completed.")

# ==========================================================
# SCENARIO 3: TEST EXECUTION VALIDATION
# ==========================================================

test_execution_data = {
    "test_case_id": "TC001",
    "execution_time": "2.5"
}

print("\n========== TEST EXECUTION VALIDATION ==========")

try:
    test_case_id = test_execution_data["test_case_id"]
    execution_time = float(test_execution_data["execution_time"])

except KeyError:
    print("Error: Test case details are missing.")

except ValueError:
    print("Error: Invalid test execution time.")

else:
    print("Test Case ID:", test_case_id)
    print("Execution Time:", execution_time)
    print("Test Execution Data Validated Successfully.")

finally:
    print("Test Execution Validation Completed.")

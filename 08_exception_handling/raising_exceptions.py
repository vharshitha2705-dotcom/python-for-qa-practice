# ==========================================================
# SCENARIO 1: API STATUS CODE VALIDATION USING RAISE
# ==========================================================

print("\n========== API STATUS CODE VALIDATION ==========")

api_status_code = 500

try:
    if not 200 <= api_status_code <= 299:
        raise ValueError("API request was not successful.")

    print("API Status Code:", api_status_code)
    print("API Validation Passed.")

except ValueError as error:
    print("API Validation Failed:", error)

# ==========================================================
# SCENARIO 2: API RESPONSE TIME VALIDATION USING CUSTOM EXCEPTION
# ==========================================================

class ResponseTimeExceededError(Exception):
    pass


print("\n========== API RESPONSE TIME VALIDATION ==========")

response_time = 5.5
expected_limit = 3.0

try:
    if response_time > expected_limit:
        raise ResponseTimeExceededError(
            "API response time exceeded the expected limit."
        )

    print("Response Time:", response_time)
    print("API Response Time Validation Passed.")

except ResponseTimeExceededError as error:
    print("Performance Validation Failed:", error)

# ==========================================================
# SCENARIO 3: TEST DATA VALIDATION USING CUSTOM EXCEPTIONS
# ==========================================================

# 1. Define a custom exception.
class InvalidTestDataError(Exception):
    pass


# 2. Create a reusable validation function.
def validate_test_case_id(test_case_id):

    if not test_case_id:
        raise InvalidTestDataError("Test case ID cannot be empty.")

    if not test_case_id.startswith("TC"):
        raise InvalidTestDataError("Invalid test case ID format.")

    return True


print("\n========== TEST DATA VALIDATION ==========")

test_case_ids = ["TC001", "", "ABC002", "TC004"]

for test_case_id in test_case_ids:

    try:
        validate_test_case_id(test_case_id)

        print(test_case_id, ": Valid Test Case ID")

    except InvalidTestDataError as error:
        print(repr(test_case_id), ":", error)
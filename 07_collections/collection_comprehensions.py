# ==========================================================
# SCENARIO 1: API RESPONSE TIME ANALYSIS USING LIST COMPREHENSION
# ==========================================================

api_response_times = [1.2, 3.5, 0.8, 4.2, 1.5, 5.1, 0.9, 2.8]

print("\n========== API RESPONSE TIME ANALYSIS ==========")

# 1. Create a new list containing all response times.
all_response_times = [
    response_time for response_time in api_response_times
]
print("\nAll Response Times:", all_response_times)

# 2. Extract response times less than 2 seconds.
fast_response_times = [
    response_time for response_time in api_response_times
    if response_time < 2.0
]
print("\nResponse Times Below 2 Seconds:", fast_response_times)

# 3. Extract response times greater than or equal to 2 seconds.
slow_response_times = [
    response_time for response_time in api_response_times
    if response_time >= 2.0
]
print("\nResponse Times 2 Seconds or Above:", slow_response_times)

# 4. Convert all response times into milliseconds.
response_times_in_milliseconds = [
    response_time * 1000 for response_time in api_response_times
]
print("\nResponse Times in Milliseconds:", response_times_in_milliseconds)

# 5. Extract response times greater than 3 seconds.
high_response_times = [
    response_time for response_time in api_response_times
    if response_time > 3.0
]
print("\nResponse Times Above 3 Seconds:", high_response_times)


# ==========================================================
# SCENARIO 2: API STATUS CLASSIFICATION USING LIST COMPREHENSION
# ==========================================================

api_status_codes = [200, 201, 400, 404, 500, 503, 204, 401, 302]

print("\n========== API STATUS CLASSIFICATION ==========")

# 1. Create a new list containing all status codes.
all_status_codes = [
    status_code for status_code in api_status_codes
]
print("\nAll Status Codes:", all_status_codes)

# 2. Classify API status codes using if-else list comprehension.
status_code_classification = [
    "Success" if 200 <= status_code <= 299
    else "Redirection" if 300 <= status_code <= 399
    else "Client Error" if 400 <= status_code <= 499
    else "Server Error" if 500 <= status_code <= 599
    else "Not Valid"
    for status_code in api_status_codes
]

# 3. Display the original codes and their classifications.
print("\n========== CLASSIFICATION RESULTS ==========")

for status_code, classification in zip(
    api_status_codes, status_code_classification
):
    print(status_code, ":", classification)

# ==========================================================
# SCENARIO 3: TEST CASE STATUS MAPPING USING DICTIONARY COMPREHENSION
# ==========================================================

test_case_ids = ["TC001", "TC002", "TC003", "TC004"]

print("\n========== TEST CASE STATUS MAPPING ==========")

# 1. Create a dictionary with default status "Not Executed".
test_case_statuses = {
    test_case_id: "Not Executed"
    for test_case_id in test_case_ids
}

print("\nTest Case Status Mapping:", test_case_statuses)

# 2. Display individual test case statuses.
for test_case_id, status in test_case_statuses.items():
    print(test_case_id, ":", status)

# ==========================================================
# SCENARIO 4: API SUCCESS RESPONSE FILTERING
# ==========================================================

api_responses = {
    "/login": 200,
    "/users": 201,
    "/orders": 500,
    "/products": 200,
    "/payments": 400,
    "/profile": 204
}

print("\n========== API SUCCESS RESPONSE ANALYSIS ==========")

# 1. Extract APIs with successful HTTP status codes.
successful_api_responses = {
    endpoint: status_code
    for endpoint, status_code in api_responses.items()
    if 200 <= status_code <= 299
}

print("\nSuccessful API Responses:", successful_api_responses)

# 2. Count successful API responses.
total_successful_apis = len(successful_api_responses)

print("Total Successful APIs:", total_successful_apis)

# ==========================================================
# SCENARIO 5: TEST EXECUTION RESULT CLASSIFICATION
# ==========================================================

test_execution_results = {
    "TC001": "Pass",
    "TC002": "Fail",
    "TC003": "Pass",
    "TC004": "Blocked",
    "TC005": "Skipped"
}

print("\n========== TEST EXECUTION RESULT CLASSIFICATION ==========")

# 1. Convert test statuses into simplified execution categories.
execution_categories = {
    test_case_id: "Successful" if status == "Pass"
    else "Unsuccessful"
    for test_case_id, status in test_execution_results.items()
}

print("\nExecution Categories:", execution_categories)

# 2. Display test case IDs and their categories.
for test_case_id, category in execution_categories.items():
    print(test_case_id, ":", category)

# ==========================================================
# SCENARIO 6: UNIQUE API STATUS CODES USING SET COMPREHENSION
# ==========================================================

api_status_codes = [200, 201, 200, 404, 500, 404, 201, 503]

print("\n========== UNIQUE API STATUS CODE ANALYSIS ==========")

# 1. Extract unique API status codes.
unique_status_codes = {
    status_code for status_code in api_status_codes
}

print("\nUnique API Status Codes:", unique_status_codes)

# 2. Find the total number of unique status codes.
total_unique_codes = len(unique_status_codes)

print("Total Unique Status Codes:", total_unique_codes)

# ==========================================================
# SCENARIO 7: UNIQUE FAILED MODULES USING SET COMPREHENSION
# ==========================================================

test_execution_results = [
    ("TC001", "Login", "Pass"),
    ("TC002", "Payment", "Fail"),
    ("TC003", "Search", "Fail"),
    ("TC004", "Payment", "Fail"),
    ("TC005", "Login", "Fail"),
    ("TC006", "Checkout", "Pass"),
    ("TC007", "Search", "Fail")
]

print("\n========== FAILED MODULE ANALYSIS ==========")

# 1. Extract unique modules containing failed test cases.
failed_modules = {
    module
    for test_case_id, module, status in test_execution_results
    if status == "Fail"
}

print("\nUnique Failed Modules:", failed_modules)

# 2. Find the total number of affected modules.
total_failed_modules = len(failed_modules)

print("Total Affected Modules:", total_failed_modules)
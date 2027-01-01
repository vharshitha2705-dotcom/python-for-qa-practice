# PYTHON COLLECTIONS - DICTIONARIES

# Dictionaries store data in key-value pairs.
# Dictionaries are ordered and mutable.
# Dictionary keys must be unique.
# Duplicate values are allowed.
# Dictionaries are created using curly braces {}.

# ==========================================================
# SCENARIO 1: TEST CASE MANAGEMENT
# ==========================================================

test_case = {
    "test_id": "TC001",
    "scenario": "Login Validation",
    "status": "Pass",
    "priority": "High"
}

print("\n========== TEST CASE MANAGEMENT ==========")

# 1. Display the complete dictionary.
print("\nTest Case Details:", test_case)

# 2. Access values using keys.
print("Test Case ID:", test_case["test_id"])
print("Test Scenario:", test_case["scenario"])
print("Test Status:", test_case["status"])
print("Test Priority:", test_case["priority"])

# 3. Access a value using get().
print("\nTest Status:", test_case.get("status"))

# 4. Access a non-existing key using get().
print("Test Environment:", test_case.get("environment"))

# 5. Check whether a key exists.
print("\nIs Test ID Available?", "test_id" in test_case)
print("Is Environment Available?", "environment" in test_case)

# 6. Find the total number of key-value pairs.
print("Total Test Case Details:", len(test_case))


# ==========================================================
# SCENARIO 2: TEST EXECUTION MANAGEMENT
# ==========================================================

test_execution = {
    "test_id": "TC001",
    "scenario": "Login Validation",
    "status": "Fail",
    "priority": "High"
}

print("\n========== TEST EXECUTION MANAGEMENT ==========")

# 1. Add a new key-value pair.
test_execution["environment"] = "QA"
print("\nAfter Adding Environment:", test_execution)

# 2. Update an existing value.
test_execution["status"] = "Pass"
print("\nAfter Updating Test Status:", test_execution)

# 3. Update multiple values using update().
test_execution.update({
    "priority": "Critical",
    "execution_time": 2.5
})
print("\nAfter Updating Multiple Values:", test_execution)

# 4. pop() - Remove a specific key and return its value.
removed_priority = test_execution.pop("priority")
print("\nRemoved Priority:", removed_priority)
print("After pop():", test_execution)

# 5. popitem() - Remove the last inserted key-value pair.
removed_item = test_execution.popitem()
print("\nRemoved Last Item:", removed_item)
print("After popitem():", test_execution)

# 6. del - Delete a specific key-value pair.
del test_execution["environment"]
print("\nAfter Deleting Environment:", test_execution)

# 7. clear() - Remove all dictionary elements.
test_execution.clear()
print("\nAfter Clearing Dictionary:", test_execution)


# ==========================================================
# SCENARIO 3: API RESPONSE DETAILS
# ==========================================================

api_response = {
    "status_code": 200,
    "response_message": "Success",
    "response_time": 1.5,
    "content_type": "JSON"
}

print("\n========== API RESPONSE DETAILS ==========")

# 1. Add a new key-value pair.
api_response["environment"] = "QA"

# 2. Update an existing value.
api_response["response_time"] = 2.1

# 3. Add API endpoint details.
api_response["api_endpoint"] = "/users"

# 4. Remove content_type using pop().
removed_content_type = api_response.pop("content_type")

print("\nRemoved Content Type:", removed_content_type)

# 5. Display the final dictionary.
print("Final API Response:", api_response)


# ==========================================================
# SCENARIO 4: API RESPONSE ANALYSIS
# ==========================================================

api_response_details = {
    "status_code": 200,
    "response_message": "Success",
    "response_time": 1.8,
    "content_type": "JSON",
    "environment": "QA"
}

print("\n========== API RESPONSE ANALYSIS ==========")

# 1. keys() - Display all dictionary keys.
print("\nAPI Response Keys:")
print(api_response_details.keys())

# 2. values() - Display all dictionary values.
print("\nAPI Response Values:")
print(api_response_details.values())

# 3. items() - Display all key-value pairs.
print("\nAPI Response Key-Value Pairs:")

for key, value in api_response_details.items():
    print(key, ":", value)

# 4. Iterate through dictionary keys.
print("\nAPI Response Field Names:")

for key in api_response_details.keys():
    print(key)

# 5. Iterate through dictionary values.
print("\nAPI Response Field Values:")

for value in api_response_details.values():
    print(value)

# 6. Find the total number of response fields.
total_response_fields = len(api_response_details)
print("\nTotal Response Fields:", total_response_fields)

# 7. Check whether a particular key exists.
print(
    "Is Status Code Available?",
    "status_code" in api_response_details
)

# ==========================================================
# SCENARIO 5: NESTED DICTIONARIES - TEST CASE MANAGEMENT
# ==========================================================

test_execution_details = {
    "TC001": {
        "scenario": "Login Validation",
        "status": "Pass",
        "priority": "High"
    },
    "TC002": {
        "scenario": "Registration Validation",
        "status": "Fail",
        "priority": "Medium"
    },
    "TC003": {
        "scenario": "Search Validation",
        "status": "Blocked",
        "priority": "Low"
    }
}

print("\n========== NESTED DICTIONARY MANAGEMENT ==========")

# 1. Display all test execution details.
print("\nTest Execution Details:", test_execution_details)

# 2. Access details of a specific test case.
print("\nTC001 Details:", test_execution_details["TC001"])

# 3. Access a specific value inside a nested dictionary.
print("TC002 Status:", test_execution_details["TC002"]["status"])

# 4. Update a nested dictionary value.
test_execution_details["TC002"]["status"] = "Pass"

# 5. Add a new field to an existing nested dictionary.
test_execution_details["TC001"]["execution_time"] = 1.5

# 6. Add a new test case.
test_execution_details["TC004"] = {
    "scenario": "Checkout Validation",
    "status": "Pass",
    "priority": "High"
}

# 7. Iterate through all test cases.
print("\n========== FINAL TEST EXECUTION REPORT ==========")

for test_id, test_details in test_execution_details.items():
    print("\nTest Case ID:", test_id)

    for key, value in test_details.items():
        print(key, ":", value)


# ==========================================================
# SCENARIO 6: TEST CONFIGURATION COPY MANAGEMENT
# ==========================================================

original_test_config = {
    "browser": "Chrome",
    "environment": "QA",
    "execution_mode": "Headless"
}

print("\n========== TEST CONFIGURATION COPY MANAGEMENT ==========")

# 1. Create a separate dictionary copy.
copied_test_config = original_test_config.copy()

# 2. Modify the copied dictionary.
copied_test_config["browser"] = "Firefox"
copied_test_config["environment"] = "Staging"

# 3. Display both dictionaries.
print("\nOriginal Configuration:", original_test_config)
print("Copied Configuration:", copied_test_config)

# 4. Check whether both variables refer to the same object.
print(
    "\nDo Both Variables Refer to the Same Dictionary?",
    original_test_config is copied_test_config
)

# 5. Compare dictionary contents.
print(
    "Are Both Dictionaries Equal?",
    original_test_config == copied_test_config
)
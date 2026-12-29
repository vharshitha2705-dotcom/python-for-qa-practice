
# PYTHON COLLECTIONS - LIST METHODS

# List methods are built-in functions used to add, remove,
# modify, search, sort and manage list elements.

# ==========================================================
# SCENARIO 1: TEST CASE MANAGEMENT
# ==========================================================

test_cases = [
    "Verify Login",
    "Verify Logout",
    "Verify Profile Update"
]


# 1. append() - Add a single element at the end of the list.

test_cases.append("Verify Password Reset")


# 2. insert() - Add an element at a specific index.

test_cases.insert(1, "Verify User Registration")


# 3. extend() - Add multiple elements from another list.

additional_test_cases = [
    "Verify Search",
    "Verify Filter",
    "Verify Pagination"
]

test_cases.extend(additional_test_cases)


# 4. Display the final test case list.

print("\n========== TEST CASE MANAGEMENT ==========")

print("\nFinal Test Case List:")

for test_case in test_cases:
    print(test_case)


# 5. Count the total number of test cases.

total_test_cases = len(test_cases)

print("\nTotal Test Cases:", total_test_cases)


# ==========================================================
# SCENARIO 2: TEST CASE CLEANUP
# ==========================================================

test_cases_for_cleanup = [
    "Verify Login",
    "Verify Logout",
    "Verify Search",
    "Verify Filter",
    "Verify Payment"
]


# 1. remove() - Remove an element using its value.

print("\n========== TEST CASE CLEANUP ==========")

test_cases_for_cleanup.remove("Verify Filter")

print("\nAfter remove():")
print(test_cases_for_cleanup)


# 2. pop() - Remove the last element and return it.

removed_last_test_case = test_cases_for_cleanup.pop()

print("\nRemoved Last Test Case:", removed_last_test_case)
print("After pop():", test_cases_for_cleanup)


# 3. pop(index) - Remove an element using its index.

removed_test_case = test_cases_for_cleanup.pop(1)

print("\nRemoved Test Case at Index 1:", removed_test_case)
print("Final Test Case List:", test_cases_for_cleanup)


# ==========================================================
# SCENARIO 3: CLEARING COMPLETED TEST CASES
# ==========================================================

completed_test_cases = [
    "Verify Login",
    "Verify Logout",
    "Verify Search",
    "Verify Payment"
]


# 1. Display the list before clearing.

print("\n========== CLEAR TEST EXECUTION RESULTS ==========")

print("\nBefore Clearing:")
print(completed_test_cases)


# 2. clear() - Remove all elements from the list.

completed_test_cases.clear()


# 3. Verify that the list is empty.

print("\nAfter Clearing:")
print(completed_test_cases)

print("Total Remaining Test Cases:", len(completed_test_cases))

print(
    "Is the Completed Test Case List Empty?",
    len(completed_test_cases) == 0
)


# ==========================================================
# SCENARIO 4: TEST EXECUTION ANALYSIS
# ==========================================================

# Sample test execution results.
test_results = [
    "Pass",
    "Fail",
    "Pass",
    "Blocked",
    "Fail",
    "Pass",
    "Pass",
    "Blocked",
    "Fail"
]

print("\n========== TEST EXECUTION ANALYSIS ==========")

# 1. count() - Count the total number of passed test cases.
passed_test_cases = test_results.count("Pass")
print("\nPassed Test Cases:", passed_test_cases)

# 2. count() - Count the total number of failed test cases.
failed_test_cases = test_results.count("Fail")
print("Failed Test Cases:", failed_test_cases)

# 3. count() - Count the total number of blocked test cases.
blocked_test_cases = test_results.count("Blocked")
print("Blocked Test Cases:", blocked_test_cases)

# 4. index() - Find the index of the first failed test case.
first_fail_index = test_results.index("Fail")
print("\nFirst Fail Index:", first_fail_index)

# 5. index() - Find the index of the first blocked test case.
first_blocked_index = test_results.index("Blocked")
print("First Blocked Index:", first_blocked_index)

# 6. Membership Check - Check whether Skipped exists.
if "Skipped" in test_results:
    skipped_index = test_results.index("Skipped")
    print("First Skipped Index:", skipped_index)
else:
    print("Skipped Result Not Found")

# 7. len() - Calculate the total number of executed test cases.
total_test_cases = len(test_results)
print("\nTotal Executed Test Cases:", total_test_cases)

# 8. Calculate the overall test execution summary.
print("\n========== EXECUTION SUMMARY ==========")
print("Total Test Cases :", total_test_cases)
print("Passed           :", passed_test_cases)
print("Failed           :", failed_test_cases)
print("Blocked          :", blocked_test_cases)


# ==========================================================
# SCENARIO 5: API RESPONSE TIME ANALYSIS
# ==========================================================

response_times = [3.5, 1.2, 4.8, 0.9, 2.1, 5.6, 1.8]

print("\n========== API RESPONSE TIME ANALYSIS ==========")

# 1. sort() - Arrange response times in ascending order.
response_times.sort()
print("\nResponse Times (Ascending):", response_times)

# 2. Identify the fastest API response time.
fastest_response_time = response_times[0]
print("Fastest Response Time:", fastest_response_time, "seconds")

# 3. sort(reverse=True) - Arrange response times in descending order.
response_times.sort(reverse=True)
print("\nResponse Times (Descending):", response_times)

# 4. Identify the slowest API response time.
slowest_response_time = response_times[0]
print("Slowest Response Time:", slowest_response_time, "seconds")

# ==========================================================
# SCENARIO 6: TEST EXECUTION ORDER
# ==========================================================

test_execution_order = [
    "Login",
    "Search",
    "Add to Cart",
    "Checkout",
    "Payment"
]

print("\n========== TEST EXECUTION ORDER ==========")

# 5. reverse() - Reverse the original execution order.
test_execution_order.reverse()

# 6. Display the reversed execution order.
print("\nReversed Test Execution Order:")
for test_case in test_execution_order:
    print(test_case)

# ==========================================================
# SCENARIO 7: TEST DATA COPY MANAGEMENT
# ==========================================================

original_test_data = [
    "Valid Username",
    "Invalid Username",
    "Valid Password",
    "Invalid Password"
]

print("\n========== TEST DATA COPY MANAGEMENT ==========")

# 1. copy() - Create a separate copy of the original list.
copied_test_data = original_test_data.copy()

print("\nOriginal Test Data:", original_test_data)
print("Copied Test Data:", copied_test_data)

# 2. append() - Add a new test data element to the copied list.
copied_test_data.append("Password Reset")

# 3. remove() - Remove an existing element from the copied list.
copied_test_data.remove("Invalid Username")

# 4. Display the original test data.
print("\nOriginal Test Data After Modification:", original_test_data)

# 5. Display the modified copied test data.
print("Modified Copied Test Data:", copied_test_data)

# 6. len() - Compare the lengths of both lists.
original_data_count = len(original_test_data)
copied_data_count = len(copied_test_data)

print("\nOriginal Test Data Count:", original_data_count)
print("Copied Test Data Count:", copied_data_count)

# 7. is - Check whether both variables refer to the same object.
are_same_list = original_test_data is copied_test_data

print("\nDo Both Variables Refer to the Same List?", are_same_list)


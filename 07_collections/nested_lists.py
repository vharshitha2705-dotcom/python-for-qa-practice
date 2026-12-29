
# ==========================================================
# SCENARIO 1: TEST CASE EXECUTION MANAGEMENT
# ==========================================================

test_case_management_data  = [
    ["TC001", "Login", "Pass"],
    ["TC002", "Registration", "Fail"],
    ["TC003", "Search", "Blocked"],
    ["TC004", "Checkout", "Pass"]
]

print("\n========== TEST CASE EXECUTION MANAGEMENT ==========")

# 1. Access the first inner list.
print("\nFirst Test Case:", test_case_management_data [0])

# 2. Access the test case ID of the second test case.
second_test_case_id = test_case_management_data [1][0]
print("\nSecond Test Case ID:", second_test_case_id)

# 3. Access the status of the third test case.
third_test_case_status = test_case_management_data [2][2]
print("Third Test Case Status:", third_test_case_status)

# 4. Update the second test case status from Fail to Pass.
test_case_management_data [1][2] = "Pass"
print("\nAfter Updating Second Test Case:")
print(test_case_management_data )

# 5. Add a new test case using append().
test_case_management_data .append(["TC005", "Logout", "Pass"])
print("\nAfter Adding New Test Case:")
print(test_case_management_data )

# 6. Remove the third test case using pop().
removed_test_case = test_case_management_data .pop(2)
print("\nRemoved Test Case:", removed_test_case)
print("After Removing Third Test Case:")
print(test_case_management_data )

# 7. Iterate through all test cases and display their details.
print("\n========== FINAL TEST EXECUTION REPORT ==========")

for test_data in test_case_management_data :
    print("\nTest Case ID:", test_data[0])
    print("Scenario:", test_data[1])
    print("Status:", test_data[2])

# 8. Calculate the total number of test cases.
total_test_cases = len(test_case_management_data )
print("\nTotal Test Cases:", total_test_cases)


# ==========================================================
# SCENARIO 2: QA TEST EXECUTION SUMMARY
# ==========================================================

test_execution_data = [
    ["TC001", "Login", "Pass"],
    ["TC002", "Registration", "Fail"],
    ["TC003", "Search", "Blocked"],
    ["TC004", "Checkout", "Pass"],
    ["TC005", "Logout", "Pass"]
]

# 1. Create an empty list to store test execution statuses.
test_statuses = []

# 2. Extract statuses from the nested list using a for loop.
for test_data in test_execution_data:
    test_statuses.append(test_data[2])

print("\n========== QA TEST EXECUTION SUMMARY ==========")
print("\nTest Execution Statuses:", test_statuses)

# 3. Count passed test cases.
total_passed_test_cases = test_statuses.count("Pass")

# 4. Count failed test cases.
total_failed_test_cases = test_statuses.count("Fail")

# 5. Count blocked test cases.
total_blocked_test_cases = test_statuses.count("Blocked")

# 6. Calculate the total number of test cases.
total_test_cases = len(test_execution_data)

# 7. Calculate the pass percentage.
pass_percentage = (
    total_passed_test_cases / total_test_cases
) * 100 if total_test_cases > 0 else 0

# 8. Display the formatted QA execution summary.
print("\n--------------- EXECUTION REPORT ---------------")
print("Total Test Cases       :", total_test_cases)
print("Passed Test Cases      :", total_passed_test_cases)
print("Failed Test Cases      :", total_failed_test_cases)
print("Blocked Test Cases     :", total_blocked_test_cases)
print("Pass Percentage        :", round(pass_percentage, 2), "%")

print("\n------------------------------------------------")



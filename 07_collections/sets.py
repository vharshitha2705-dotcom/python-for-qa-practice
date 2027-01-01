# ==========================================================
# PYTHON COLLECTIONS - SETS
# ==========================================================

# Sets store unique elements.
# Sets are unordered and mutable.
# Sets do not allow duplicate values.
# Sets do not support indexing or slicing.
# Sets are created using curly braces {}.
# An empty set is created using set(), not {}.
# Set elements must be immutable (hashable).


# ==========================================================
# SCENARIO 1: BROWSER COMPATIBILITY VALIDATION
# ==========================================================

supported_browsers = {
    "Chrome",
    "Firefox",
    "Edge",
    "Safari",
    "Chrome",
    "Firefox"
}

print("\n========== BROWSER COMPATIBILITY VALIDATION ==========")

# 1. Display all unique browsers.
print("\nSupported Browsers:", supported_browsers)

# 2. Find the total number of unique browsers.
total_browsers = len(supported_browsers)
print("Total Unique Browsers:", total_browsers)

# 3. Check whether a browser exists.
print("Is Chrome Supported?", "Chrome" in supported_browsers)
print("Is Opera Supported?", "Opera" in supported_browsers)

# 4. Iterate through all supported browsers.
print("\nAvailable Browsers:")

for browser in supported_browsers:
    print("-", browser)

# 5. Create an empty set.
unsupported_browsers = set()

print("\nEmpty Set:", unsupported_browsers)
print("Data Type:", type(unsupported_browsers))


# ==========================================================
# SCENARIO 2: DUPLICATE TEST EXECUTION RESULTS
# ==========================================================

test_execution_statuses = {
    "Pass",
    "Fail",
    "Pass",
    "Blocked",
    "Fail",
    "Skipped"
}

print("\n========== TEST EXECUTION STATUS ANALYSIS ==========")

# 1. Display all unique execution statuses.
print("\nUnique Test Execution Statuses:", test_execution_statuses)

# 2. Find the total number of unique statuses.
total_unique_statuses = len(test_execution_statuses)
print("Total Unique Statuses:", total_unique_statuses)

# 3. Check whether "Pass" exists.
is_pass_available = "Pass" in test_execution_statuses
print("Is Pass Available?", is_pass_available)

# 4. Check whether "Not Executed" exists.
is_not_executed_available = "Not Executed" in test_execution_statuses
print("Is Not Executed Available?", is_not_executed_available)

# 5. Iterate through all unique execution statuses.
print("\nAvailable Execution Statuses:")

for status in test_execution_statuses:
    print("-", status)


# ==========================================================
# SCENARIO 3: TEST ENVIRONMENT MANAGEMENT USING SET METHODS
# ==========================================================

test_environments = {"QA", "UAT", "Production"}

print("\n========== TEST ENVIRONMENT MANAGEMENT ==========")

# 1. Add a single environment using add().
test_environments.add("Staging")
print("\nAfter Adding Staging:", test_environments)

# 2. Add multiple environments using update().
new_environments = ["Development", "Pre-Production"]

test_environments.update(new_environments)
print("After Adding Multiple Environments:", test_environments)

# 3. Remove an existing environment using remove().
test_environments.remove("Production")
print("After Removing Production:", test_environments)

# 4. Safely discard an environment using discard().
test_environments.discard("Performance")
print("After Discarding Performance:", test_environments)

# 5. Remove and capture an arbitrary environment using pop().
removed_environment = test_environments.pop()

print("\nRemoved Environment:", removed_environment)
print("Remaining Environments:", test_environments)

# 6. Display the total number of remaining environments.
total_environments = len(test_environments)
print("Total Remaining Environments:", total_environments)


# ==========================================================
# SCENARIO 4: TEST CASE COMPARISON ACROSS BUILDS
# ==========================================================

build_A_test_cases = {"TC001", "TC002", "TC003", "TC004"}
build_B_test_cases = {"TC003", "TC004", "TC005", "TC006"}

print("\n========== TEST CASE COMPARISON ACROSS BUILDS ==========")

# 1. Union (|): Combine all unique test cases.
all_test_cases = build_A_test_cases | build_B_test_cases

print("\nAll Unique Test Cases:", all_test_cases)

# 2. Intersection (&): Find common test cases.
common_test_cases = build_A_test_cases & build_B_test_cases

print("Common Test Cases:", common_test_cases)

# 3. Difference (-): Find test cases available only in Build A.
only_in_build_A = build_A_test_cases - build_B_test_cases

print("Test Cases Only in Build A:", only_in_build_A)

# 4. Difference (-): Find test cases available only in Build B.
only_in_build_B = build_B_test_cases - build_A_test_cases

print("Test Cases Only in Build B:", only_in_build_B)

# 5. Symmetric Difference (^): Find test cases that differ between builds.
different_test_cases = build_A_test_cases ^ build_B_test_cases

print("Different Test Cases Across Builds:", different_test_cases)

# 6. Perform the same operations using set methods.
print("\n========== SET METHOD ALTERNATIVES ==========")

print("Union:", build_A_test_cases.union(build_B_test_cases))
print("Intersection:", build_A_test_cases.intersection(build_B_test_cases))
print("Difference:", build_A_test_cases.difference(build_B_test_cases))
print(
    "Symmetric Difference:",
    build_A_test_cases.symmetric_difference(build_B_test_cases)
)


# ==========================================================
# SCENARIO 5: SET COPYING
# ==========================================================

original_browsers = {"Chrome", "Firefox", "Edge"}

print("\n========== SET COPYING ==========")

# 1. Create a copy of the original set.
copied_browsers = original_browsers.copy()

# 2. Add a browser to the copied set.
copied_browsers.add("Safari")

print("\nOriginal Browsers:", original_browsers)
print("Copied Browsers:", copied_browsers)

# 3. Compare both sets.
print("Are Both Sets Equal?", original_browsers == copied_browsers)

# 4. Check whether both variables refer to the same object.
print("Are Both Sets Identical?", original_browsers is copied_browsers)


# ==========================================================
# SCENARIO 6: CLEARING A SET
# ==========================================================

test_statuses = {"Pass", "Fail", "Blocked", "Skipped"}

print("\n========== CLEARING TEST EXECUTION STATUSES ==========")

# 1. Display statuses before clearing.
print("\nBefore Clearing:", test_statuses)

# 2. Remove all elements using clear().
test_statuses.clear()

# 3. Display statuses after clearing.
print("After Clearing:", test_statuses)

# 4. Verify that the set is empty.
print("Total Remaining Statuses:", len(test_statuses))
print("Is Set Empty?", len(test_statuses) == 0)

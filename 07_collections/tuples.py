# PYTHON COLLECTIONS - TUPLES

# Tuples are ordered and immutable.
# Tuples allow duplicate values.
# Tuples support indexing, slicing and iteration.
# Tuples are created using parentheses ().

# ==========================================================
# SCENARIO 1: BROWSER COMPATIBILITY TESTING
# ==========================================================

browser_versions = (
    "Chrome 120",
    "Firefox 121",
    "Edge 119",
    "Safari 17",
    "Chrome 120"
)

print("\n========== BROWSER COMPATIBILITY TESTING ==========")

# 1. Display all browser versions.
print("\nBrowser Versions:", browser_versions)

# 2. Access elements using positive and negative indexing.
print("First Browser Version:", browser_versions[0])
print("Last Browser Version:", browser_versions[-1])

# 3. Find the total number of browser versions.
total_browsers = len(browser_versions)
print("Total Browser Versions:", total_browsers)

# 4. Check browser availability using membership operators.
print("Is Firefox 121 Supported?", "Firefox 121" in browser_versions)
print("Is Opera 110 Supported?", "Opera 110" in browser_versions)

# 5. Extract the first three browser versions using slicing.
print("First Three Browser Versions:", browser_versions[:3])

# 6. count() - Count duplicate browser versions.
chrome_count = browser_versions.count("Chrome 120")
print("Chrome 120 Count:", chrome_count)

# 7. index() - Find the first occurrence of a browser.
chrome_index = browser_versions.index("Chrome 120")
print("Chrome 120 First Index:", chrome_index)


# ==========================================================
# SCENARIO 2: API RESPONSE VALIDATION
# ==========================================================

api_status_codes = (200, 201, 400, 404, 500, 200, 204, 200)

print("\n========== API RESPONSE VALIDATION ==========")

# 1. Count occurrences of status code 200.
success_status_count = api_status_codes.count(200)
print("\nSuccessful Responses:", success_status_count)

# 2. Find the first index of status code 404.
not_found_index = api_status_codes.index(404)
print("404 Status Code First Index:", not_found_index)

# 3. Count occurrences of status code 500.
server_error_count = api_status_codes.count(500)
print("Server Error Responses:", server_error_count)

# 4. Find the first index of status code 200.
success_status_index = api_status_codes.index(200)
print("200 Status Code First Index:", success_status_index)


# ==========================================================
# SCENARIO 3: TEST ENVIRONMENT CONFIGURATION
# ==========================================================

frontend_browsers = ("Chrome", "Firefox", "Edge")
test_environments = ("Development", "QA", "Staging", "Production")

print("\n========== TEST ENVIRONMENT CONFIGURATION ==========")

# 1. Iterate through all test environments.
print("\nAvailable Test Environments:")

for environment in test_environments:
    print(environment)

# 2. Check whether the QA environment exists.
print("\nIs QA Environment Available?", "QA" in test_environments)

# 3. Extract selected environments using slicing.
selected_environments = test_environments[1:3]
print("Selected Environments:", selected_environments)

# 4. Concatenate two tuples to create a new tuple.
all_test_configurations = frontend_browsers + test_environments
print("\nCombined Test Configurations:", all_test_configurations)

# 5. Demonstrate tuple immutability.
# Tuples cannot be modified after creation.
# The following operations raise errors:

# frontend_browsers[0] = "Safari"  # TypeError
# frontend_browsers.append("Safari")  # AttributeError
# frontend_browsers.remove("Firefox")  # AttributeError


# ==========================================================
# SCENARIO 4: LIST AND TUPLE CONVERSION
# ==========================================================

supported_browsers = ["Chrome", "Firefox", "Edge"]

print("\n========== LIST AND TUPLE CONVERSION ==========")

# 1. Convert a list into a tuple using tuple().
browser_tuple = tuple(supported_browsers)
print("\nList Converted into Tuple:", browser_tuple)

# 2. Convert a tuple into a list using list().
browser_list = list(browser_tuple)
print("Tuple Converted into List:", browser_list)

# 3. Modify the converted list.
browser_list.append("Safari")
print("Updated Browser List:", browser_list)

# 4. Verify that the original tuple remains unchanged.
print("Original Browser Tuple:", browser_tuple)
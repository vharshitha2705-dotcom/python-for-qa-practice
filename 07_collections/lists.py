
# PYTHON COLLECTIONS - LISTS

# Lists are used to store multiple values in a single variable.
# Lists are ordered, mutable and allow duplicate values.
# List indexing starts from 0.
# Lists are created using square brackets [].

# ==========================================================
# Scenario 1: BROWSER COMPATIBILITY TESTING
# ==========================================================

# 1. CREATING A LIST

supported_browsers = [
    "Chrome",
    "Firefox",
    "Edge",
    "Safari",
    "Opera"
]

print("\nSupported Browsers:")
print(supported_browsers)


# 2. ACCESSING LIST ELEMENTS - POSITIVE INDEXING
# Positive indexing starts from 0.

print("\nAccessing Browsers using Positive Indexing:")

print("First Browser:", supported_browsers[0])
print("Second Browser:", supported_browsers[1])
print("Third Browser:", supported_browsers[2])


# 3. ACCESSING LIST ELEMENTS - NEGATIVE INDEXING
# Negative indexing starts from -1 (last element).

print("\nAccessing Browsers using Negative Indexing:")

print("Last Browser:", supported_browsers[-1])
print("Second Last Browser:", supported_browsers[-2])


# 4. FINDING THE LENGTH OF A LIST
# len() returns the total number of elements in a list.

total_browsers = len(supported_browsers)

print("\nTotal Supported Browsers:", total_browsers)


# 5. CHECKING WHETHER AN ELEMENT EXISTS
# The 'in' operator checks whether an element exists in a list.
# It returns a Boolean value: True or False.

chrome_available = "Chrome" in supported_browsers
brave_available = "Brave" in supported_browsers

print("\nBrowser Availability:")

print("Is Chrome Supported?", chrome_available)
print("Is Brave Supported?", brave_available)


# 6. CHECKING WHETHER AN ELEMENT DOES NOT EXIST
# The 'not in' operator checks whether an element is absent.

opera_not_supported = "Opera" not in supported_browsers

print("\nBrowser Validation:")

print("Is Opera Not Supported?", opera_not_supported)


# 7. ITERATING THROUGH A LIST
# A for loop can access each element in a list one by one.

print("\nSupported Browser List:")

for browser in supported_browsers:
    print(browser)

# ==========================================================
# SCENARIO 2: API RESPONSE VALIDATION - LIST SLICING
# ==========================================================

api_status_codes = [200, 201, 204, 400, 401, 404, 500, 503]

# 1. Extract the first four status codes.
print("\nFirst Four Status Codes:")
print(api_status_codes[:4])

# 2. Extract the last three status codes.
print("\nLast Three Status Codes:")
print(api_status_codes[-3:])

# 3. Extract status codes from index 2 to index 5.
# Stop index 6 is excluded.
print("\nStatus Codes from Index 2 to 5:")
print(api_status_codes[2:6])

# 4. Extract every alternate status code.
print("\nAlternate Status Codes:")
print(api_status_codes[::2])

# 5. Reverse the list using slicing.
print("\nReversed Status Codes:")
print(api_status_codes[::-1])

# 6. Extract the first three status codes using negative indexing.
print("\nFirst Three Status Codes using Negative Indexing:")
print(api_status_codes[-8:-5])



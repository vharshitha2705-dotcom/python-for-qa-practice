
# 1. Basic for loop using a list
numbers = [10, 20, 30, 40]

for i in numbers:
    print(i)


# 2. for loop using range()
# Starts from 0 and excludes the stop value
for i in range(6):
    print(i)


# 3. range(start, stop)
# Starts from 1 and excludes 6
for i in range(1, 6):
    print(i)


# 4. range(start, stop, step)
# Prints numbers by skipping 1 value each time
for i in range(1, 6, 2):
    print(i)


# 5. Iterating through a string
name = "Python"

for char in name:
    print(char)


# 6. Iterating through a list of strings
browsers = ["Chrome", "Firefox", "Edge"]

for browser in browsers:
    print(browser)


# 7. Using enumerate()
# Returns both index and value
languages = ["Python", "JavaScript", "Java"]

for index, language in enumerate(languages):
    print(index, language)


# 8. Using enumerate() with a custom starting index
for index, language in enumerate(languages, start=1):
    print(index, language)


# 9. Nested for loop
# A loop inside another loop
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)


# 10. Using break
# Stops the loop when the condition is satisfied
for i in range(1, 6):
    if i == 4:
        break
    print(i)


# 11. Using continue
# Skips the current iteration when the condition is satisfied
for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 12. Using else with for loop
# Else executes when the loop completes normally
for i in range(1, 4):
    print(i)
else:
    print("Loop completed")


# 13. Using else with break
# Else does not execute if the loop terminates using break
for i in range(1, 6):
    if i == 3:
        break
    print(i)
else:
    print("Loop completed")

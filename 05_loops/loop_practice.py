
# 1. Print the multiplication table of a given number.
num = 5

for n in range(1, 11):
    print(f"{num} * {n} = {num * n}")


# 2. Calculate the sum of numbers from 1 to 100.
total = 0

for i in range(1, 101):
    total += i

print("Sum:", total)


# 3. Find the factorial of a given number.
number = 5
factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    while number > 0:
        factorial *= number
        number -= 1

    print("Factorial:", factorial)


# 4. Reverse a string using a loop.
name = "Harshitha"
reversed_name = ""

for char in name:
    reversed_name = char + reversed_name

print("Reversed string:", reversed_name)


# 5. Count the vowels in a given string.
value = "Python"
vowels = {"a", "e", "i", "o", "u"}
vowel_count = 0

for char in value.lower():
    if char in vowels:
        vowel_count += 1

print("Vowel count:", vowel_count)


# 6. Find the largest number in a list without using max().
numbers = [10, 50, 20, 40, 30]

if numbers:
    largest_number = numbers[0]

    for number in numbers:
        if number > largest_number:
            largest_number = number

    print("Largest number:", largest_number)
else:
    print("List is empty")


# 7. Count how many times a particular element appears in a list.
values = ["a", "b", "c", "c", "f", "b", "c"]
element = "c"
element_count = 0

for value in values:
    if value == element:
        element_count += 1

print("Element count:", element_count)


# 8. Reverse a number.
# Example: 1234 -> 4321
number = 1234
reversed_number = 0

while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number = number // 10

print("Reversed number:", reversed_number)


# 9. Count the number of digits in a given number.
number = 2324335345
number = abs(number)
digit_count = 0

if number == 0:
    digit_count = 1
else:
    while number > 0:
        digit_count += 1
        number = number // 10

print("Number of digits:", digit_count)


# 10. Given a list of test results:
# Count passed and failed test cases.
# Print only failed test cases.

results = ["Pass", "Fail", "Pass", "Pass", "Fail"]

pass_count = 0
fail_count = 0

for result in results:
    if result == "Pass":
        pass_count += 1

    elif result == "Fail":
        print("Failed test case:", result)
        fail_count += 1

    else:
        print("Unknown status:", result)

final_result = {
    "Pass": pass_count,
    "Fail": fail_count
}

print("Test execution summary:", final_result)


# 11. Given a list of HTTP status codes:
# Print each status code.
# Count successful responses (2xx).
# Count unsuccessful responses (4xx and 5xx).

status_codes = [200, 201, 404, 500, 200, 401]

successful_count = 0
unsuccessful_count = 0

for status_code in status_codes:
    print("HTTP Status Code:", status_code)

    if 200 <= status_code < 300:
        successful_count += 1

    elif 400 <= status_code < 600:
        unsuccessful_count += 1

response_count = {
    "Successful": successful_count,
    "Unsuccessful": unsuccessful_count
}

print("API Response Summary:", response_count)

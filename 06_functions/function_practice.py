
# 1. Create a function subtract() that accepts two numbers and returns their difference.

def subtract(num1, num2):
    return num1 - num2

print(subtract(4, 10))
print(subtract(100, 40))


# 2. Create a function is_even() that accepts a number and returns True if it is even, otherwise False.

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

print(is_even(20))
print(is_even(4321))


# 3. Create a function find_largest() that accepts three numbers and returns the largest number.

def find_largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(find_largest(20, 30, 40))
print(find_largest(20, 20, 20))
print(find_largest(20, 30, 30))


# 4. Create a function count_vowels() that accepts a string and returns the number of vowels.

def count_vowels(value):
    vowels = ['a', 'e', 'i', 'o', 'u']
    vowel_count = 0

    for char in value.lower():
        if char in vowels:
            vowel_count += 1

    return vowel_count

print(count_vowels("AEIOUaeiou"))
print(count_vowels("bqwuie"))
print(count_vowels("bcd"))


# 5. Create a function reverse_string() that accepts a string and returns the reversed string.

def reverse_string(value):
    reversed_value = ""

    for char in value:
        reversed_value = char + reversed_value

    return reversed_value

print(reverse_string("Harshi"))


# 6. Create a function factorial() that accepts a number and returns its factorial.

def factorial(num):
    if num < 0:
        return "Factorial is not defined for negative numbers"

    output = 1

    while num > 0:
        output *= num
        num -= 1

    return output

print(factorial(4))
print(factorial(5))
print(factorial(0))
print(factorial(-2))


# 7. Create a function calculate_discount() that accepts price and discount percentage and returns the final price.

def calculate_discount(price, discount):
    discount_price = price * (discount / 100)
    final_price = price - discount_price

    return final_price

print(calculate_discount(100, 10))
print(calculate_discount(500, 20))


# 8. Create a function check_palindrome() that accepts a string and returns True if it is a palindrome, otherwise False.

def check_palindrome(value):
    reversed_value = ""

    for char in value:
        reversed_value = char + reversed_value

    if value.lower() == reversed_value.lower():
        return True
    else:
        return False

print(check_palindrome("Racecar"))
print(check_palindrome("abc"))


# 9. Create a function count_digits() that accepts a number and returns the number of digits.

def count_digits(number):
    number = str(abs(number))

    if number.isdigit():
        return len(number)
    else:
        return "Not a valid number"

print(count_digits(1231023))
print(count_digits(-12345))
print(count_digits(0))


# 10. Create a function get_grade() that accepts marks and returns a grade.

# Marks       Grade
# 90–100        A
# 80–89         B
# 70–79         C
# 60–69         D
# Below 60      F

def get_grade(marks):
    if marks < 0 or marks > 100:
        return "Not Valid Marks"
    elif marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

print(get_grade(95))
print(get_grade(85))
print(get_grade(75))
print(get_grade(65))
print(get_grade(45))
print(get_grade(110))


# 11. Create a function validate_http_status() that accepts an HTTP status code.

# 2xx -> Success
# 4xx -> Client Error
# 5xx -> Server Error
# Other -> Other

def validate_http_status(status_code):
    if 200 <= status_code < 300:
        return "Success"
    elif 400 <= status_code < 500:
        return "Client Error"
    elif 500 <= status_code < 600:
        return "Server Error"
    else:
        return "Other"

print(validate_http_status(200))
print(validate_http_status(201))
print(validate_http_status(404))
print(validate_http_status(500))
print(validate_http_status(302))
print(validate_http_status(999))


# 12. Create a function validate_response_time() that accepts response time in seconds.

# Less than or equal to 2 -> Acceptable
# Greater than 2 -> Slow Response

def validate_response_time(response_time):
    if response_time <= 2:
        return "Acceptable"
    else:
        return "Slow Response"

print(validate_response_time(2))
print(validate_response_time(5))


# 13. Create a function count_test_results() that accepts a list of test results and returns Pass, Fail and Unknown counts.

def count_test_results(test_results):
    pass_count = 0
    fail_count = 0
    unknown_count = 0

    for test_result in test_results:
        if test_result == "Pass":
            pass_count += 1
        elif test_result == "Fail":
            fail_count += 1
        else:
            unknown_count += 1

    return {
        "Pass Count": pass_count,
        "Fail Count": fail_count,
        "Unknown Count": unknown_count
    }

print(count_test_results(["Pass", "Fail", "Pass", "Fail"]))
print(count_test_results(["Pass", "Skip", "Fail"]))


# 14. Create a function validate_login() that accepts username and password.

def validate_login(username, password):
    if username == "admin" and password == "admin@123":
        return "Login Successful"
    else:
        return "Invalid Credentials"

print(validate_login("admin", "admin@123"))
print(validate_login("john", "john@123"))


# 15. Create a function calculate_average_response_time() that accepts a list of API response times and returns their average.

def calculate_average_response_time(response_times):
    if len(response_times) == 0:
        return "No response times available"

    total_response_time = 0

    for response_time in response_times:
        total_response_time += response_time

    average = total_response_time / len(response_times)

    return average

print(calculate_average_response_time([1.2, 2.5, 0.8, 3.0, 1.5]))
print(calculate_average_response_time([2.0, 4.0]))
print(calculate_average_response_time([]))

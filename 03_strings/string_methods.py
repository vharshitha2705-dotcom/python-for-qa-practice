
# Python Conditional Statements - Programming Practice

# 1. Check whether a person is eligible to vote.

age = 18

if age >= 18:
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")


# 2. Check whether a number is divisible by 5 and 11.

num = 55

if num % 5 == 0 and num % 11 == 0:
    print("Divisible by both 5 and 11")
else:
    print("Not divisible by both 5 and 11")


# 3. Check whether a year is a leap year.
# A leap year is divisible by 400 OR divisible by 4 but not by 100.

year = 2000

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 4. Grade calculation based on marks.

marks = 75

if marks < 0 or marks > 100:
    print("Invalid Marks")
elif marks >= 90:
    print("Grade: A+")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
elif marks >= 35:
    print("Grade: E")
else:
    print("Grade: F")


# 5. Check whether a character is a vowel or consonant.

vowels = ['a', 'e', 'i', 'o', 'u']
char = 'C'

if len(char) != 1 or not char.isalpha():
    print("Invalid Character")
elif char.lower() in vowels:
    print("Vowel")
else:
    print("Consonant")


# 6. Check whether a person is eligible for a job
# based on age and experience.
# Assumption: Minimum age is 21 and experience is 2 years.

age = 35
experience = 3

if age >= 21 and experience >= 2:
    print("Eligible for the Job")
else:
    print("Not Eligible for the Job")


# 7. Simple calculator using conditional statements.

num1 = 10
num2 = 20
operation = '*'

if operation == '+':
    print("Result:", num1 + num2)
elif operation == '-':
    print("Result:", num1 - num2)
elif operation == '*':
    print("Result:", num1 * num2)
elif operation == '/':
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")


# 8. Login validation using username and password.

username = "john"
password = "john@123"

if username == "john" and password == "john@123":
    print("Login Successful")
else:
    print("Login Failed")


# 9. Check whether a number is between a given range.

number = 50

if 0 < number < 100:
    print("Number is within the range")
else:
    print("Number is outside the range")


# 10. Validate HTTP status codes.

status_code = 400

if status_code == 200:
    print("OK")
elif status_code == 400:
    print("Bad Request")
elif status_code == 401:
    print("Unauthorized")
elif status_code == 404:
    print("Not Found")
elif status_code == 500:
    print("Internal Server Error")
else:
    print("Unknown or Unsupported Status Code")

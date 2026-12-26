# Programming Practice

# 1. Check whether a person is eligible to vote.
age = 18
if(age >= 18):
    print("Eligible to Vote")
else:
    print("Not Eligible to Vote")


# 2. Check whether a number is divisible by 5 and 11.
num = 55
if(num % 5 == 0):
    if(num % 11 == 0):
        print("Divisble by both 5 & 11")
    else:
        print("Not divisible by 11")
else:
    print("Not divisible by 5")


# 3. Check whether a year is a leap year.
year = 2000
if(year % 4 == 0 & year % 100 == 0):
    print("Leap Year")
else:
    print("Not a leap year")


# 4. Grade calculation based on marks.
marks = 75
if(marks > 90):
    print("Grade : A+")
elif(marks > 80 & marks <= 90):
    print("Grade : A")
elif(marks > 70 & marks <= 80):
    print("Grade : B")
elif(marks > 60 & marks <= 70):
    print("Grade : C")
elif(marks > 50 & marks <= 60):
    print("Grade : D")
elif(marks > 35 & marks <= 50):
    print("Grade : E")
else:
    print("Grade : F")


# 5. Check whether a character is a vowel or consonant.
vowels = ['a','e','i','o','u']
char = 'c'
if(char in vowels):
    print("Vowel")
else:
    print("Consonant")


# 6. Check whether a person is eligible for a job based on age and experience.
age = 35
experince = 3
if(age > 20 & experince < 2):
    print("Eligible")
else:
    print("Not Eligible")


# 7. Simple calculator using conditional statements.
num1 = 10
num2 = 20
operation = '*'
if(operation == '+'):
    print(num1 + num2)
elif(operation == '-'):
    print(num1 - num2)
elif(operation == '*'):
    print(num1 * num2)
elif(operation == '/'):
    print(num1 / num2)

# 8. Login validation using username and password.
username = "john"
password = "john@123"
if(username == "john" & password == "john@1234"):
    print("Login Successful")
else:
    print("Login Failed")

# 9. Check whether a number is between a given range.
a = 1000
if(a> 0 & a<100):
    print("In Range")
else:
    print("Out of Range")

# 10. Validate HTTP status codes (200, 400, 401, 404, 500).
statuscode = 400
if(statuscode == 200):
    print("OK")
elif(statuscode == 400):
    print("Bad Request")
elif(statuscode == 401):
    print("No Authorization")
elif(statuscode == 404):
    print("Not Found")
elif(statuscode == 500):
    print("Internal Server Error")
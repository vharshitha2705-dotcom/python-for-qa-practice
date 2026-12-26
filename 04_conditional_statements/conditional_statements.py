
# Python Conditional Statements

# 1. Simple if statement
age = 25

if age >= 18:
    print("Eligible to Vote")


# 2. if-else statement
number = 10

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A+")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
else:
    print("Grade C")


# 4. Nested if statement
number = 55

if number % 5 == 0:
    if number % 11 == 0:
        print("Divisible by both 5 and 11")
    else:
        print("Divisible by 5 but not by 11")
else:
    print("Not divisible by 5")


# 5. Using logical AND
age = 25
experience = 3

if age >= 21 and experience >= 2:
    print("Eligible")
else:
    print("Not Eligible")


# 6. Using logical OR
day = "Saturday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")


# 7. Using logical NOT
is_active = False

if not is_active:
    print("Account is Inactive")


# 8. Using comparison operators
a = 10
b = 20

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

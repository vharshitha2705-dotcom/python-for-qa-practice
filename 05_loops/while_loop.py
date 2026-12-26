
# 1. Basic while loop
i = 1

while i < 6:
    print(i)
    i = i + 1


# 2. Print even numbers using while loop
j = 1

while j < 6:
    if j % 2 == 0:
        print(j)
    j = j + 1


# 3. Decrementing using while loop
count = 5

while count > 0:
    print(count)
    count -= 1


# 4. Using break
# Stop the loop when number reaches 4
num = 1

while num <= 10:
    if num == 4:
        break
    print(num)
    num += 1


# 5. Using continue
# Skip number 3
value = 0

while value < 5:
    value += 1

    if value == 3:
        continue

    print(value)


# 6. Using else with while loop
# Else executes when the loop completes normally
x = 1

while x <= 3:
    print(x)
    x += 1
else:
    print("Loop completed")


# 7. Using else with break
# Else will not execute when break terminates the loop
y = 1

while y <= 5:
    if y == 3:
        break

    print(y)
    y += 1
else:
    print("Loop completed")

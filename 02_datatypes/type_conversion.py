# Type Conversion in Python

# 1. Integer to Float
number = 10
converted_float = float(number)

print(converted_float)
print(type(converted_float))


# 2. Float to Integer
price = 25.75
converted_int = int(price)

print(converted_int)  # Decimal part is removed
print(type(converted_int))


# 3. Integer to String
age = 25
converted_string = str(age)

print(converted_string)
print(type(converted_string))


# 4. String to Integer
number_string = "100"
converted_number = int(number_string)

print(converted_number)
print(type(converted_number))


# 5. String to Float
price_string = "99.50"
converted_price = float(price_string)

print(converted_price)
print(type(converted_price))


# 6. Integer to Boolean
value = 1
converted_bool = bool(value)

print(converted_bool)
print(type(converted_bool))
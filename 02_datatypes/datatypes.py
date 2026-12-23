# Python Data Types

# 1. Numeric Data Types

# Integer
number = 10

# Float
decimal_number = 10.25

# Complex
complex_number = 100 + 50j

# 2. String Data Type
# Strings can be declared using single or double quotes.
first_name = 'Hello'
last_name = "World"

# String concatenation
print(first_name + " " + last_name)


# 3. List Data Type
# A list stores multiple values in a single variable.
# Lists support different data types.
# Lists are ordered, indexed and mutable.

values = [1, 2, "Hello", 20.90]

# Accessing the first element (index 0)
print(values[0])

# Accessing the last element (negative indexing)
print(values[-1])

# Accessing a subset of elements (slicing)
# The ending index is excluded.
print(values[1:3])

# Inserting a value at a specific index
values.insert(3, "World")
print(values)

# Adding an element at the end
values.append(45)
print(values)

# Updating an existing element
values[3] = "Python"
print(values)

# Deleting an element using its index
del values[1]
print(values)


# 4. Tuple Data Type
# Tuples are ordered and indexed.
# Unlike lists, tuples are immutable.

sample_tuple = (1, 2, 3)

# Accessing tuple elements
print(sample_tuple[0])

# Updating tuple elements is not allowed.
# sample_tuple[2] = 4  # This raises a TypeError.


# 5. Dictionary Data Type
# Dictionaries store data in key-value pairs.
# Keys must be unique.
# Dictionaries are mutable.

sample_dict = {1: 2, "a": 3, "b": "Hello"}

# Accessing values using keys
print(sample_dict[1])
print(sample_dict["b"])

# Adding a new key-value pair
sample_dict["c"] = "Python"
print(sample_dict)

# Updating an existing value
sample_dict["a"] = 100
print(sample_dict)


# 6. Set Data Type
# Sets store unique elements.
# Sets are mutable and do not support indexing.

sample_set = {1, 2, 3, 3, 4}

# Duplicate values are automatically removed.
print(sample_set)

# Adding an element
sample_set.add(5)
print(sample_set)


# 7. Boolean Data Type
# Boolean values can be True or False.

is_active = True
print(is_active)


# 8. None Data Type
# None represents the absence of a value.

result = None
print(result)
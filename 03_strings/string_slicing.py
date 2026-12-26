
# Python String Indexing and Slicing

firstname = "Harshitha"

# 1. Positive Indexing
# Index starts from 0

print(firstname[0])  # First character
print(firstname[1])  # Second character
print(firstname[3])  # Fourth character

# 2. Negative Indexing
# Negative indexing starts from -1

print(firstname[-1])  # Last character
print(firstname[-2])  # Second last character

# 3. String Slicing
# Syntax: string[start:end]
# Ending index is excluded

print(firstname[0:6])  # Characters from index 0 to 5
print(firstname[2:5])
print(firstname[:5])   # Starts from beginning
print(firstname[3:])   # Till the end

# 4. Negative Index Slicing

print(firstname[-5:-1])

# 5. Slicing with Step
# Syntax: string[start:end:step]

print(firstname[0:8:2])  # Every second character
print(firstname[::2])    # Every second character from beginning
print(firstname[1::2])   # Every alternate character

# 6. Reversing a String

print(firstname[::-1])

# 7. Extracting First and Last Characters

print(firstname[0] + firstname[-1])


# Python String Methods

# Declaring string variables
firstname = "Harshitha"
lastname = "Veeravalli"
nickname = "harshi"

# 1. String Concatenation
print(firstname + " " + lastname)

# Using f-string formatting
print(f"My name is {firstname} {lastname}")

# 2. Checking String Presence
print("Harshi" in firstname)
print("xyz" not in firstname)

# 3. Case Conversion

# Convert string to lowercase
print(firstname.lower())

# Convert string to uppercase
print(firstname.upper())

# Capitalize the first character
print(nickname.capitalize())

# Convert first character of each word to uppercase
print("python programming".title())

# 4. Removing Extra Spaces

new_string = "    Harshi    "

# Remove spaces from both sides
print(new_string.strip())

# Remove spaces from the left side
print(new_string.lstrip())

# Remove spaces from the right side
print(new_string.rstrip())

# 5. Splitting a String
# split() converts a string into a list

message = "Python is easy to learn"
print(message.split())

# Split using a specific separator
data = "Harshitha,QA,Python"
print(data.split(","))

# 6. Joining Strings
words = ["Python", "is", "interesting"]
print(" ".join(words))

# 7. Replacing Characters or Substrings
text = "I like Java"
print(text.replace("Java", "Python"))

# 8. Finding a Substring
language = "Python Programming"
print(language.find("Program"))
print(language.find("Java"))  # Returns -1 if not found

# 9. Counting Occurrences
sample = "banana"
print(sample.count("a"))

# 10. Checking String Properties

print("Python".isalpha())       # Only alphabets
print("12345".isdigit())        # Only digits
print("Python123".isalnum())    # Alphabets and numbers
print("   ".isspace())          # Only whitespace

# 11. Checking Start and End of a String

email = "harshi@gmail.com"

print(email.startswith("harshi"))
print(email.endswith(".com"))



# PART 1: STRINGS

# 1. Creating a String
# A string is a sequence of characters.

name = "Diksha"
print("Name:", name)


# 2. String Indexing
# Access individual characters using their positions.
# Indexing starts from 0.

word = "Python"

print("First character:", word[0])
print("Third character:", word[2])
print("Last character:", word[-1])


# 3. String Slicing
# Extract a part of a string using start and end indexes.
# The ending index is not included.

print("First three characters:", word[0:3])
print("Last three characters:", word[3:])


# 4. String Length
# len() returns the number of characters in a string.

print("Length:", len(word))
# length will be 6 . 


# 5. Uppercase and Lowercase
# upper() converts all characters to uppercase.
# lower() converts all characters to lowercase.

message = "Hello Python"

print("Uppercase:", message.upper())
print("Lowercase:", message.lower())


# 6. startswith() and endswith()
# startswith() checks whether a string begins with given text.
# endswith() checks whether a string ends with given text.

sentence = "Learning Python is interesting"

print("Starts with Learning:", sentence.startswith("Learning"))
print("Ends with interesting:", sentence.endswith("interesting"))
# ans will be true or false 

# 7. Using str() with Non-String Objects
# str() converts other data types into strings.

age = 20
marks = 85.5

print("Age:", str(age))
print("Marks:", str(marks))

# Joining strings and numbers using str().
result = "My marks are " + str(marks)
print(result)


# 8. String index() Method
# index() returns the position of the first occurrence
# of the specified character or substring.
# It raises an error if the value is not found.

text = "I am learning Python"

print("Index of Python:", text.index("Python"))
print("Index of learning:", text.index("learning"))
# python is at 15th and learning is at 6th

# 9. String format() Method
# format() inserts values into placeholders {}.

student_name = "Diksha"
subject = "Python"
score = 90

print("My name is {}.".format(student_name))
print("I am learning {}.".format(subject))
print("{} scored {} marks.".format(student_name, score))


# 10. Using : Inside format()
# A colon introduces formatting instructions.


# Example: :03d displays an integer using three digits,
# adding zeros at the beginning if needed.
number = 7

print("Formatted number: {:03d}".format(number))



# PART 2: DICTIONARIES



# 11. Creating a Dictionary
# A dictionary stores information as key-value pairs.

student = {
    "name": "Diksha",
    "course": "Computer Engineering",
    "marks": 85
}

print("\nStudent Details:", student)


# 12. Accessing Dictionary Values
# Use the key to access its corresponding value.

print("Name:", student["name"])
print("Course:", student["course"])



# 13. Adding New Items
# Add a new key-value pair by assigning a value to a new key.

student["year"] = "Second Year"

print("After adding year:", student)


# 14. Updating Dictionary Values
# Assign a new value to an existing key.

student["marks"] = 90

print("After updating marks:", student)




# 15. Checking Whether a Key Exists
# The in operator checks whether a key is present.

print("Is name present?", "name" in student)
print("Is age present?", "age" in student)


# 16. Dictionary Methods

# keys() returns all dictionary keys.
print("Keys:", student.keys())

# values() returns all dictionary values.
print("Values:", student.values())

# items() returns key-value pairs.
print("Items:", student.items())



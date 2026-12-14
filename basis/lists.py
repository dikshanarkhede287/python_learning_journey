
# Python Learning Journey
# Topic: Lists and Tuples

# 1. Creating a List
# A list stores multiple values in a single variable.
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

print("Original List:", fruits)
#list can have a list in it also
student=[['rohan',34],['mia',7]]


# 2. Indexing
# Indexing is used to access an element using its position.
# List indexing starts from 0.

print("\n--- Indexing ---")
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
#-1 means get the last element
#for list in a list you can access as follows
mia[0][1] 
#it will get you 34


# 3. Slicing
# Slicing is used to access a range of elements.
# The ending index is not included.

print("\n--- Slicing ---")
print("First three fruits:", fruits[0:3])
print("Fruits from index 2:", fruits[2:])
print("Last two fruits:", fruits[-2:])


# 4. Updating a List
# We can change an element by assigning a new value to its index.

print("\n--- Updating ---")
fruits[1] = "Pineapple"
print("Updated List:", fruits)
#to swap two positions lets say first and last elemnts without using temp
fruit[0],fruit[-1]= fruit[-1],fruit[0]


# 5. Searching in a List
# The 'in' operator checks whether an element exists in a list.

print("\n--- Searching ---")
search_item = input("Enter a fruit to search: ")

if search_item in fruits:
    print(search_item, "is present in the list.")
else:
    print(search_item, "is not present in the list.")


# 6. Changing a List
# Lists are mutable, which means we can add or remove elements.

print("\n--- Changing a List ---")

# append() adds an element at the end.
fruits.append("Watermelon")
print("After append:", fruits)

# insert() adds an element at a specified index.
fruits.insert(1, "Strawberry")
print("After insert:", fruits)

# remove() removes a specific element.
fruits.remove("Mango")
print("After remove:", fruits)

# pop() removes an element using its index.
fruits.pop(0)
print("After pop:", fruits)


# 7. Creating a Tuple
# A tuple stores multiple values but ..cannot.. be modified after creation.

colors = ("Red", "Blue", "Green", "Yellow")

print("\n--- Tuples ---")
print("Original Tuple:", colors)





# index() returns the first position of an element.
print("Index of 30:", numbers.index(30))

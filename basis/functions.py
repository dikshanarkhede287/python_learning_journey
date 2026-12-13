# Kaggle Python - Functions

# Example 1: Simple function

def greet():
    print("Hello! Welcome to Python.")

greet()


# Example 2: Function with an argument

def greet_student(name):
    print("Hello", name)

greet_student("Diksha")


# Example 3: Function with return value

def add(a, b):
    return a + b

result = add(10, 20)

print("Sum:", result)


# Example 4: Function with user input

def square(number):
    return number * number

num = int(input("Enter a number: "))

print("Square:", square(num))
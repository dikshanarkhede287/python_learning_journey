# Kaggle Python - Conditionals

# Example 1: If statement

age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")


# Example 2: If, elif and else

marks = int(input("Enter your marks: "))

if marks >= 75:
    print("Distinction")

elif marks >= 40:
    print("Pass")

else:
    print("Fail")


# Example 3: Multiple conditions

temperature = int(input("Enter temperature: "))

if temperature > 30:
    print("It is hot.")

elif temperature >= 20:
    print("The weather is moderate.")

else:
    print("It is cold.")
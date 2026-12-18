
# PYTHON IMPORTS AND EXTERNAL LIBRARIE

# 1. WHAT IS A MODULE?
#
# A module is a Python file that contains code.
# It can contain functions, variables and classes.
#
# Modules help us reuse code instead of writing
# everything from the beginning.
#
# Examples of Python modules:
# math, random, statistics


# 2. IMPORTING A COMPLETE MODULE

# Syntax:
# import module_name

import math

# To use a function from the module,
# write module_name.function_name()

print(math.pi)
print(math.floor(4.8))

# Explanation:
# math is the module name.
# sqrt(), pow(), ceil() and floor() are functions.
# pi is a constant available in the math module.


# 3. IMPORTING A MODULE USING AN ALIAS


# An alias is another name given to a module.
# It makes the module name shorter.

# Syntax:
# import module_name as alias_name

import math as mt

print(mt.sqrt(36))
print(mt.pi)
print(mt.factorial(5))

# Here, mt is the alias for math.
# We can use mt instead of writing math every time.



# 4. IMPORTING EVERYTHING FROM A MODULE

# Syntax:
# from module_name import *

from math import *

print(sqrt(64))
print(pow(3, 2))
print(pi)

# Explanation:
# The * symbol imports the available public names
# from the module into the current program.
#
# We can use the functions directly without
# writing the module name.
#
# Note:
# This method is generally not recommended because
# it can create naming conflicts and make code
# harder to understand.



# 5. IMPORTING SELECTED FUNCTIONS

# We can import only the functions or values
# that we need from a module.

# Syntax:
# from module_name import function_name

from math import log, pi

print(log(10))
print(pi)

# We can import multiple names separated by commas.
# We do not need to write math.log() or math.pi
# after importing them this way.



# 6. EXPLORING MODULES


# Python provides useful functions to explore modules.

# type()
# It tells us the type of an object.

print(type(math))

# dir()
# It displays the names and attributes available
# inside a module.

print(dir(math))

# help()
# It provides information and documentation
# about a module, function or object.





# 7. WHAT ARE EXTERNAL LIBRARIES?


# External libraries are collections of reusable
# code developed by other programmers.
#
# They provide functions and tools for different tasks.
#
# Some libraries are included with Python.
# Others need to be installed separately.
#
# We can install external libraries using pip.
#
# Example:
# python -m pip install numpy



# 8. INTRODUCTION TO NUMPY


# NumPy stands for Numerical Python.
#
# It is a Python library used for numerical computing.
# It provides support for arrays and mathematical
# operations on large amounts of data.

# Importing NumPy using an alias:

import numpy as np

# np is the commonly used alias for NumPy.



# 9. CREATING NUMPY ARRAYS


# A NumPy array stores elements in an organised structure.

numbers = np.array([10, 20, 30, 40, 50])

print(numbers)

# Creating a two-dimensional array:

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(matrix)



# 10. ACCESSING NUMPY ARRAY ELEMENTS


# Array indexing starts from 0.

print(numbers[0])
print(numbers[1])
print(numbers[2])

# Accessing an element from a 2D array:

print(matrix[0, 1])

# Explanation:
# matrix[0, 1] means:
# Row index = 0
# Column index = 1



# 11. NUMPY ARRAY OPERATIONS

# NumPy allows us to perform mathematical
# operations directly on arrays.

values = np.array([10, 20, 30, 40])

print(values + 5)
print(values - 5)
print(values * 2)
print(values / 10)

# Operations are applied to each element.




# 12. NUMPY RANDOM MODULE


# NumPy also provides a random module.
# It is used to generate random numbers and arrays.

# Generating one random integer:

random_number = np.random.randint(1, 10)

print(random_number)

# The range starts at 1 and ends before 10.


# Generating multiple random integers:

random_numbers = np.random.randint(1, 100, size=5)

print(random_numbers)

# size=5 means that five random integers are generated.


# Generating random decimal numbers:

random_values = np.random.rand(5)

print(random_values)

# rand(5) generates five random decimal values
# between 0 and 1.



# 13. INTRODUCTION TO TENSORFLOW


# TensorFlow is an external Python library.
#
# It is used for machine learning and deep learning.
#
# It provides tools to build, train and evaluate
# machine learning and neural network models.

# Installation:
# python -m pip install tensorflow

# Importing TensorFlow:
# import tensorflow as tf

# tf is the commonly used alias for TensorFlow.
#
# We will explore TensorFlow in the deep learning
# stage of our Affective Computing learning journey.


# IMPORTANT POINTS TO REMEMBER


# 1. A module is a Python file containing reusable code.
# 2. import module_name imports a complete module.
# 3. import module_name as alias gives it a shorter name.
# 4. from module import * imports public names.
# 5. from module import name imports selected names.
# 6. type() tells us the type of an object.
# 7. dir() displays available names and attributes.
# 8. help() provides documentation.
# 9. NumPy is used for numerical computing.
# 10. NumPy arrays support element-wise operations.
# 11. numpy.random generates random values.
# 12. TensorFlow is used for machine learning
#     and deep learning.


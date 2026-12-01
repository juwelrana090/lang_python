# Functions
def function_name(parameters):
    # Function body
    # return result
    pass

# Function create with parameters
def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print("The sum is:", result)

print("\n")

def greet_user(name):
    return f"Hello, {name}!"


user_name = input("Enter your name: ")
greeting = greet_user(user_name)
print(greeting)

# Scope and Lifetime of Variables
## Scope
### Local Scope
def local_scope_example():
    local_variable = "I am a local variable."
    print(local_variable)


### Global Scope
global_variable = "I am a global variable."
print(global_variable)
def global_scope_example():
    print(global_variable)

print("\n")
# Importing Modules and Using Built-in Functions
print("Using the math module:")
import math
print("The square root of 16 is:", math.sqrt(16))

print("\n")
# Importing specific functions from a module
from math import factorial
print("The factorial of 5 is:", factorial(5))

print("\n")
from math import sqrt
print("The square root of 25 is:", sqrt(25))

print("\n")
# Use aliases for modules
import math as m
print("The cosine of 0 is:", m.cos(0))


print("\n")
# Exercise 1:   Example of using a custom function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1) 

# Function to print the factorial of a number
def print_factorial(num):
    result = factorial(num)
    print(f"The factorial of {num} is: {result}")

print_factorial(5)




# Exercise 2: Build a Custom Python Module 
# 

import my_module as mm

num1 = 10
num2 = 5

print(f"Addition: {num1} + {num2} = {mm.add(num1, num2)}")
print(f"Subtraction: {num1} - {num2} = {mm.subtract(num1, num2)}")
print(f"Multiplication: {num1} * {num2} = {mm.multiply(num1, num2)}")
print(f"Division: {num1} / {num2} = {mm.divide(num1, num2)}")


print("\n")
print("\n")
print("\n")


# git add . && git commit -m "Completed functions.py with examples of function definitions, scope, and module usage" && git push origin master && clear
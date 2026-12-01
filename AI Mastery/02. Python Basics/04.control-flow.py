
print("Conditional Statements and Loops in Python")
# Conditional Statements
my_integer = 42
if my_integer > 0:
    print("The integer is positive.")
else:
    print("The integer is not positive.")


print("\n")
# Example 1: Checking a condition with an if statement
print("# Example 1: Checking a condition with an if statement")
number = 10
if number > 0:
    print("The number is positive.")
elif number == 0:
    print("The number is zero.")
else:
    print("The number is negative.")


print("\n")
# Example 2: Using logical operators in conditions
print("Example 2: Using logical operators in conditions")
age = 25
if age >= 18 and age < 65:
    print("You are an adult.")
elif age < 18:
    print("You are a minor.")
else:
    print("You are a senior citizen.")

print("\n")
print("Loops")
print("\n")

# Loops 

# Syntax for for-loop
# loop through a list of items
print("For Loop Example:")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


# Loop with range
print("\n")
print("For Loop with Range Example:")
for i in range(5):
    print(i)


# While Loop Example
print("\n")
print("While Loop Example:")
count = 5
while count > 0:
    print(count)
    count -= 1


print("\n")
# Using break and continue for Control Flow
print("Using break and continue for Control Flow:")

print("\n")
print("Example: Using break and continue in a loop")
for i in range(10):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    if i % 2 == 0:
        print("Skipping even number:", i)
        continue
    print("Current number:", i)




print("\n")
# Checking if Number is Prime
print("Checking if a number is prime:")

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if (num % i) == 0:
            print(num, "is not a prime number.")
            break
    else:
        print(num, "is a prime number.")
else:
    print(num, "is not a prime number.")



print("\n") 
# Create a Menu-Driven Calculator
print("Menu-Driven Calculator:")

# Define functions for basic arithmetic operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error! Division by zero."


# Create a menu-driven calculator
while True:
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter choice (1/2/3/4/5): ")

    if choice == '5':
        print("Exiting the calculator.")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(num1, "+", num2, "=", add(num1, num2))
    elif choice == '2':
        print(num1, "-", num2, "=", subtract(num1, num2))
    elif choice == '3':
        print(num1, "*", num2, "=", multiply(num1, num2))
    elif choice == '4':
        print(num1, "/", num2, "=", divide(num1, num2))
    else:
        print("Invalid input")

# git add . && git commit -m "Completed control flow examples with conditional statements, loops, prime number check, and menu-driven calculator" && git push origin master && clear
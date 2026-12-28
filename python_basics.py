# Challenge 32 - Python Basics
# Variables, Data Types and Input/Output

name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("\n--- Student Details ---")
print("Name:", name)
print("Age:", age)

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

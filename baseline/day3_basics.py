
# 1. Variables
student_name = "Karthik"
age = 20
cgpa = 8.69

print("Name:", student_name)
print("Age:", age)
print("CGPA:", cgpa)

# 2. Data Types
number = 25
decimal = 8.69
language = "Python"
is_student = True

print("\n--- Data Types ---")
print(type(number))
print(type(decimal))
print(type(language))
print(type(is_student))


# 3. User Input
print("\n--- User Input ---")
name = input("Enter your name: ")
department = input("Enter your department: ")

print("Welcome", name)
print("Department:", department)


# 4. Type Conversion
print("\n--- Type Conversion ---")
student_age = int(input("Enter your age: "))
student_cgpa = float(input("Enter your CGPA: "))

print("Age:", student_age)
print("CGPA:", student_cgpa)
print("Age type:", type(student_age))
print("CGPA type:", type(student_cgpa))


# 5. Basic Arithmetic Operations
print("\n--- Arithmetic Operations ---")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

if b != 0:
    print("Division:", a / b)
else:
    print("Division is not possible")

# 6. Final Output
print("\nDay 3 Python Fundamentals Completed!")

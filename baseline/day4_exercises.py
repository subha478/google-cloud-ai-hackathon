# DAY 4 - CONDITIONAL AND LOOP EXERCISES

# 1. Even or Odd
number = 17

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 2. Pass or Fail
marks = 75

if marks >= 40:
    print("Pass")
else:
    print("Fail")

# 3. Positive, Negative or Zero
number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# 4. Find the Largest of Three Numbers
a = 25
b = 40
c = 15

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 5. Sum of First 10 Natural Numbers
total = 0

for i in range(1, 11):
    total = total + i

print("Sum:", total)

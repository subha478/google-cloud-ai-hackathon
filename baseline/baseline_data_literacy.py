# 1: Calculate Total Sales
sales = [100, 200, 150, 250]

total_sales = sum(sales)

print("Problem 1 - Total Sales:", total_sales)

# 2: Calculate Average Marks
marks = [70, 80, 60, 90]

average = sum(marks) / len(marks)

print("Problem 2 - Average Marks:", average)

# 3: Find Highest Temperature

temperatures = [32, 35, 30, 38, 33]

highest = max(temperatures)

print("Problem 3 - Highest Temperature:", highest)

# 4: Count Students Above 75
scores = [65, 80, 90, 72, 85, 60]

count = 0

for score in scores:
    if score > 75:
        count += 1

print("Problem 4 - Students Above 75:", count)

# 5: Identify Missing Values
student_marks = [80, 90, None, 70, 85]

missing_count = student_marks.count(None)

print("Problem 5 - Missing Values:", missing_count)
# Challenge 32 - Student Marks Analysis

marks = []

for i in range(5):
    mark = int(input("Enter mark: "))
    marks.append(mark)

total = sum(marks)
average = total / 5

print("Total Marks:", total)
print("Average Marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

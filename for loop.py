
marks = [85, 90, 78, 88, 95]

total = 0

for mark in marks:
    print("Mark:", mark)
    total = total + mark

average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

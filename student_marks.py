
print("==== STUDENT MARKS CALCULATOR ====")

name = input("Enter student name: ")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

print("\n===== RESULT =====")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", average)

if average >= 75:
    print("Grade: Distinction")

elif average >= 60:
    print("Grade: First Class")

elif average >= 40:
    print("Grade: Pass")

else:
    print("Grade: Fail")
  


import numpy as np

# STEP 1: Create student marks array

marks = np.array([
    [85, 90, 78, 88],
    [76, 82, 91, 80],
    [92, 89, 95, 94],
    [65, 70, 75, 72],
    [88, 84, 86, 90]
])

student_names = np.array([
    "Student 1",
    "Student 2",
    "Student 3",
    "Student 4",
    "Student 5"
])

subjects = ["Python", "Java", "Maths", "Science"]

# STEP 2: Display the dataset

print("\n===== STUDENT MARKS =====")
print(marks)

# STEP 3: Array information

print("\n===== ARRAY INFORMATION =====")
print("Dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Total Elements:", marks.size)
print("Data Type:", marks.dtype)

# STEP 4: Indexing

print("\n===== INDEXING =====")
print("Third Student Marks:", marks[2, :])
print("Second Student Marks:", marks[1, :])
print("First Subject Marks:", marks[:, 0])

# STEP 5: Slicing

print("\n===== SLICING =====")
print("First Three Students:\n", marks[0:3, :])
print("Last Two Students:\n", marks[3:5, :])
print("First Two Subjects:\n", marks[:, 0:2])

# STEP 6: Calculate total marks

total_marks = np.sum(marks, axis=1)

print("\n===== TOTAL MARKS =====")
for i in range(len(student_names)):
    print(student_names[i], ":", total_marks[i])

# STEP 7: Calculate average marks

average_marks = np.mean(marks, axis=1)

print("\n===== AVERAGE MARKS =====")
for i in range(len(student_names)):
    print(student_names[i], ":", round(average_marks[i], 2))

# STEP 8: Find highest and lowest marks

highest_mark = np.max(marks)
lowest_mark = np.min(marks)

print("\n===== HIGHEST AND LOWEST MARKS =====")
print("Highest Mark:", highest_mark)
print("Lowest Mark:", lowest_mark)

# STEP 9: Find subject-wise average

subject_average = np.mean(marks, axis=0)

print("\n===== SUBJECT-WISE AVERAGE =====")
for i in range(len(subjects)):
    print(subjects[i], ":", round(subject_average[i], 2))

# STEP 10: Find the topper

topper_index = np.argmax(average_marks)

print("\n===== TOPPER =====")
print("Topper:", student_names[topper_index])
print("Average:", round(average_marks[topper_index], 2))

# STEP 11: Find the lowest-performing student

lowest_index = np.argmin(average_marks)

print("\n===== LOWEST PERFORMANCE =====")
print("Student:", student_names[lowest_index])
print("Average:", round(average_marks[lowest_index], 2))

# STEP 12: Generate student report

print("\n===== FINAL STUDENT REPORT =====")

for i in range(len(student_names)):

    print("\nName:", student_names[i])
    print("Total:", total_marks[i])
    print("Average:", round(average_marks[i], 2))

    if average_marks[i] >= 90:
        print("Grade: A")

    elif average_marks[i] >= 80:
        print("Grade: B")

    elif average_marks[i] >= 70:
        print("Grade: C")

    elif average_marks[i] >= 50:
        print("Grade: D")

    else:
        print("Grade: Fail")

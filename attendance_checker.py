# Student Attendance Checker

student_name = input("Enter student name: ").strip()
student_course = input("Enter student's course: ").strip()

while True:
    try:
        total_classes = int(input("Enter total number of classes held: "))
        if total_classes <= 0:
            print("Total classes must be greater than 0.")
            continue
        break
    except ValueError:
        print("Please enter a valid whole number.")

while True:
    try:
        classes_attended = int(input("Enter number of classes attended: "))
        if 0 <= classes_attended <= total_classes:
            break
        print("Classes attended must be between 0 and the total classes held.")
    except ValueError:
        print("Please enter a valid whole number.")

attendance_percentage = (classes_attended / total_classes) * 100

print("\n----- Attendance Result -----")
print(f"Student name: {student_name}")
print(f"Course: {student_course}")
print(f"Attendance percentage: {attendance_percentage:.2f}%")

if attendance_percentage >= 75:
    print("Allowed for exam")
else:
    print("Not allowed for exam")

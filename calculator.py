
print("STUDENT MARKS CALCULATOR")

name = input("Enter student name: ")

subject1 = float(input("Enter marks in Subject 1: "))
subject2 = float(input("Enter marks in Subject 2: "))
subject3 = float(input("Enter marks in Subject 3: "))

total = subject1 + subject2 + subject3
percentage = (total / 300) * 100

print("\n----- RESULT -----")
print("Student Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", round(percentage, 2), "%")

if percentage >= 80:
    print("Grade: A")
elif percentage >= 70:
    print("Grade: B")
elif percentage >= 60:
    print("Grade: C")
elif percentage >= 50:
    print("Grade: D")
else:
    print("Grade: Fail")
    print("Project successfully synchronized with GitHub.")
    

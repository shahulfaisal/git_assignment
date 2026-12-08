print("================================")
print("      STUDENT GRADE MASTER")
print("================================")

name = input("Enter student name: ")

english = float(input("Enter English marks: "))
maths = float(input("Enter Maths marks: "))
science = float(input("Enter Science marks: "))
computer = float(input("Enter Computer marks: "))
social = float(input("Enter Social Studies marks: "))

marks = [english, maths, science, computer, social]

if any(mark < 0 or mark > 100 for mark in marks):
    print("Invalid marks! Enter marks between 0 and 100.")

else:
    total = sum(marks)
    average = total / 5

    if min(marks) < 35:
        grade = "F"
        result = "FAIL"
    else:
        result = "PASS"

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "E"

    print("\n================================")
    print("        STUDENT REPORT CARD")
    print("================================")
    print("Student Name :", name)
    print("Total Marks  :", total, "/ 500")
    print("Percentage   :", round(average, 2), "%")
    print("Grade        :", grade)
    print("Result       :", result)
    print("================================")
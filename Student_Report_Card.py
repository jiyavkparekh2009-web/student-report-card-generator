
# student-report-card-generator

print("\n" + "=" * 40)
print("\nStudent Report Card Generator")
print("\n" + "=" * 40)

students = int(input("Enter number of students: "))

names = []
py_marks = []
h_marks = []
D_marks = []

i = 0
j = 0

while (i < students):
    name = input(f"Enter name of student{i+1}: ")
    names.append(name)

    Python = int(input(f"Enter marks of python : "))
    py_marks.append(Python)

    Html = int(input(f"Enter marks of html : "))
    h_marks.append(Html)

    DBMS = int(input(f"Enter marks of DBMS : "))
    D_marks.append(DBMS)

    i += 1

while (j < students):
    ad = py_marks[j] + h_marks[j] + D_marks[j]
    per = (ad / 300) * 100

    def Total():
        '''
        This Function calculates the total marks of student
        '''
        addition = py_marks[j] + h_marks[j] + D_marks[j]
        print(f"Total : {addition}")

    def grade():
        '''
        This Function calculates the Grade of student
        '''
        if (per >= 90 and per <= 100):
            g = "A"
        elif (per >= 60 and per <= 90):
            g = "B"
        elif (per >= 40 and per <= 60):
            g = "C"
        else:
            g = "D"

        print(f"Grade : {g}")


    print("\n" + "=" * 40)
    print(f"      REPORT CARD - STUDENT {j + 1}")
    print("=" * 40)

    print(f"Name        : {names[j]}")
    print(f"Python Marks: {py_marks[j]}")
    print(f"HTML Marks  : {h_marks[j]}")
    print(f"DBMS Marks  : {D_marks[j]}")
    Total()
    print(f"Percentage  : {per:.2f}%")
    grade()


    print("=" * 40)

    j += 1
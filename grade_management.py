# Hail Private School Management System
# Version 2 - Improved Grade Management

total = 0

while True:
    try:
        number_of_students = int(
            input("Enter number of students: ")
        )

        if number_of_students > 0:
            break
        else:
            print("Number of students must be greater than zero.")

    except ValueError:
        print("Please enter a valid number.")

for student in range(1, number_of_students + 1):

    print("Student", student)

    while True:
        try:
            mark = float(input("Enter student mark: "))

            if 0 <= mark <= 100:
                total += mark
                break
            else:
                print("Invalid mark! Enter a mark from 0 to 100.")

        except ValueError:
            print("Please enter a numeric mark.")

average = total / number_of_students

print("Total marks:", total)
print("Average marks:", average) .

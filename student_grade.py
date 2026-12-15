# Student Grade Calculator using match-case (Python 3.10+)

marks = int(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")
else:
    grade = marks // 10

    match grade:
        case 10 | 9:
            print("Grade: A")
        case 8:
            print("Grade: B")
        case 7:
            print("Grade: C")
        case 6:
            print("Grade: D")
        case _:
            print("Grade: F")

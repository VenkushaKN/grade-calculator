# Student Grade Calculator
# Name: Venkusha
# Week 2 Project - Control Flow & Data Structures

# ---------- Grade Function ----------
def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent!"
    elif avg >= 80:
        return "B", "Very Good!"
    elif avg >= 70:
        return "C", "Good"
    elif avg >= 60:
        return "D", "Needs Improvement"
    else:
        return "F", "Failed"


# ---------- Input Validation ----------
def get_marks(subject):
    while True:
        try:
            mark = float(input(f"{subject}: "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100!")
        except:
            print("Enter numbers only!")


# ---------- Main Program ----------
def main():
    print("="*50)
    print("        STUDENT GRADE CALCULATOR")
    print("="*50)

    # number of students
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n > 0:
                break
            else:
                print("Enter positive number!")
        except:
            print("Invalid input!")

    students = []

    # collecting data
    for i in range(n):
        print(f"\n--- Student {i+1} ---")

        name = input("Name: ")

        math = get_marks("Math")
        science = get_marks("Science")
        english = get_marks("English")

        avg = (math + science + english) / 3
        grade, comment = calculate_grade(avg)

        students.append([name, avg, grade, comment])

    # ---------- Display Table ----------
    print("\nRESULTS")
    print("-"*60)
    print(f"{'Name':<15}{'Average':<10}{'Grade':<10}{'Comment'}")
    print("-"*60)

    averages = []

    for s in students:
        print(f"{s[0]:<15}{s[1]:<10.1f}{s[2]:<10}{s[3]}")
        averages.append(s[1])

    # ---------- Statistics ----------
    class_avg = sum(averages)/len(averages)
    highest = max(averages)
    lowest = min(averages)

    for s in students:
        if s[1] == highest:
            top_student = s[0]
        if s[1] == lowest:
            low_student = s[0]

    print("\nCLASS STATISTICS")
    print("-"*40)
    print("Total Students:", n)
    print("Class Average:", round(class_avg,1))
    print("Highest:", top_student, highest)
    print("Lowest:", low_student, lowest)


if __name__ == "__main__":
    main()
# https://github.com/chenyvxijian/lab11-YH-TR
# Partner 1: Yun Hao
# Partner 2: Tejal Rana

"""
calculator.py
- Defines functions used to create a simple calculator
"""

def load_students():
    students = {}

    with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                student_id = line[:3]
                student_name = line[3:].strip()
                students[student_id] = student_name

    return students

def find_assignment_id(assignments, assignment_name):
    for assignment_id, assignment in assignments.items():
        if assignment["name"].lower() == assignment_name.lower():
            return assignment_id

    return None


def show_student_grade(student_name, students, assignments, submissions):
    student_id = None

    for current_id, current_name in students.items():
        if current_name.lower() == student_name.lower():
            student_id = current_id
            break

    if student_id is None:
        print("Student not found")
        return

    earned_points = 0

    for submitted_student_id, assignment_id, percent in submissions:
        if submitted_student_id == student_id:
            assignment_points = assignments[assignment_id]["points"]
            earned_points += assignment_points * percent / 100

    course_grade = round(earned_points / TOTAL_COURSE_POINTS * 100)
    print("Course grade:", str(course_grade) + "%")


def show_assignment_statistics(assignment_name, assignments, submissions):
    assignment_id = find_assignment_id(assignments, assignment_name)

    if assignment_id is None:
        print("Assignment not found")
        return

    scores = [
        percent
        for student_id, submitted_assignment_id, percent in submissions
        if submitted_assignment_id == assignment_id
    ]

    if not scores:
        print("Assignment not found")
        return

    print("Minimum:", round(min(scores), 2))
    print("Average:", round(sum(scores) / len(scores), 2))
    print("Maximum:", round(max(scores), 2))


def show_assignment_graph(assignment_name, assignments, submissions):
    assignment_id = find_assignment_id(assignments, assignment_name)

    if assignment_id is None:
        print("Assignment not found")
        return

    scores = [
        percent
        for student_id, submitted_assignment_id, percent in submissions
        if submitted_assignment_id == assignment_id
    ]

    if not scores:
        print("Assignment not found")
        return

    plt.hist(scores, bins=[0, 25, 50, 75, 100], edgecolor="black")
    plt.title(assignment_name)
    plt.xlabel("Percentage earned")
    plt.ylabel("Number of students")
    plt.xticks([0, 25, 50, 75, 100])
    plt.show()


def main():
    students = load_students()
    assignments = load_assignments()
    submissions = load_submissions()

    while True:
        print("\n1. Student grade")
        print("2. Assignment statistics")
        print("3. Assignment graph")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            show_student_grade(name, students, assignments, submissions)

        elif choice == "2":
            name = input("Enter assignment name: ").strip()
            show_assignment_statistics(name, assignments, submissions)

        elif choice == "3":
            name = input("Enter assignment name: ").strip()
            show_assignment_graph(name, assignments, submissions)

        elif choice == "4":
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()

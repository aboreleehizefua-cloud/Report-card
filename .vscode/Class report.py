"""Day 4 Project: Class Report Card System

Reuses:
- calculate_average(total, count)
- get_grade(average)
- get_valid_score(subject_label)
"""


def calculate_average(total, count):
    """Returns the average of 'total' over 'count' subjects."""
    return total / count


def get_grade(average):
    """Returns a letter grade based on the average."""
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def get_valid_score(subject_label):
    """Ask the user for a score between 0 and 100 for the given subject."""
    while True:
        raw_input_value = input(f"Enter score for {subject_label} (0-100):")
        try:
            score = float(raw_input_value)
        except ValueError:
            print("That's not a number. Please try again.")
            continue

        if score < 0 or score > 100:
            print("Score must be between 0 and 100. Please try again.")
            continue

        return score


def collect_one_student():
    """Ask for one student's name and scores; return (name, average)."""
    name = input("Enter student's name: ")

    while True:
        raw = input(f"How many subjects did {name} take? ")
        try:
            num_subjects = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if num_subjects <= 0:
            print("Number of subjects must be at least 1.")
            continue
        break

    total = 0.0
    for i in range(num_subjects):
        score = get_valid_score(f"Subject {i + 1}")
        total += score

    average = calculate_average(total, num_subjects)
    return name, average


def run_class_report():
    while True:
        raw = input("How many students are in the class? ")
        try:
            num_students = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if num_students <= 0:
            print("Number of students must be at least 1.")
            continue
        break

    names = []
    averages = []

    for _ in range(num_students):
        name, average = collect_one_student()
        names.append(name)
        averages.append(average)

    print("\n--- CLASS REPORT CARD ---")
    for i in range(len(names)):
        grade = get_grade(averages[i])
        print(f"{names[i]}: Average = {averages[i]:.2f}, Grade = {grade}")

    class_average = calculate_average(sum(averages), len(averages))
    print(f"\nClass average: {class_average:.2f}")

    topper_name = names[0]
    topper_average = averages[0]
    topper_index = 0

    for i in range(1, len(averages)):
        if averages[i] > topper_average:
            topper_average = averages[i]
            topper_name = names[i]
            topper_index = i

    print(f"Class topper: {topper_name} (Average = {topper_average:.2f})")


if __name__ == "__main__":
    run_class_report()


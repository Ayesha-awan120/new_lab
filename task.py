def calculate_total(marks):
    return sum(marks)


def calculate_percentage(marks):
    return sum(marks) / 300 * 100


def get_result(mark):
    if mark >= 50:
        return "Pass"
    else:
        return "Fail"


def show(name, a, b, c):
    marks = [a, b, c]

    print("Name:", name)

    for i, mark in enumerate(marks, start=1):
        print("Subject", i, ":", get_result(mark))

    total = calculate_total(marks)
    percentage = calculate_percentage(marks)

    print("Total:", total)
    print("Percentage:", percentage)


# Simple checks for the extracted functions
assert calculate_total([80, 40, 90]) == 210
assert calculate_percentage([80, 40, 90]) == 70.0
assert get_result(80) == "Pass"
assert get_result(40) == "Fail"
assert get_result(50) == "Pass"

show("Ali", 80, 40, 90)
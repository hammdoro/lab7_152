def can_register(current, course, gpa, advisor_ok):
    total = current + course
    return total <= 22
def can_register(current, course, gpa, advisor_ok):
    total = current + course
    return total <= 22 or (advisor_ok and total <= 25)
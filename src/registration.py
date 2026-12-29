def can_register(current, course, gpa, advisor_ok):
    total = current + course
    if gpa < 2.00:
        return total <= 15
    return total <= 22 or (advisor_ok and total <= 25)
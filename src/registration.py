def can_register(current, course, gpa, advisor_ok):
    if current < 0:
        raise ValueError
    if not 0 <= gpa <= 4:
        raise ValueError
    if not 1 <= course <= 4:
        raise ValueError
    total = current + course
    if gpa < 2.00:
        return total <= 15
    return total <= 22 or (advisor_ok and total <= 25)
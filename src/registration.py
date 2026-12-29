MAX_NORMAL = 22
MAX_APPROVED = 25
MAX_LOW_GPA = 15


def can_register(current, course, gpa, advisor_ok):
    if current < 0:
        raise ValueError
    if not 0 <= gpa <= 4:
        raise ValueError
    if not 1 <= course <= 4:
        raise ValueError
    total = current + course
    if gpa < 2.00:
        return total <= MAX_LOW_GPA
    return total <= MAX_NORMAL or (advisor_ok and total <= MAX_APPROVED)


class RegistrationService:
    def __init__(self, repo, notifier):
        self.repo = repo
        self.notifier = notifier

    def register(self, student):
        self.repo.save(student)
        self.notifier.send_confirmation(student)
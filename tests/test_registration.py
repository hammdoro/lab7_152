import pytest
from registration import can_register


def test_total_22():
    assert can_register(18, 4, 3.0, False) is True

def test_total_23():
    assert can_register(19, 4, 3.0, False) is False

def test_advisor_23():
    assert can_register(19, 4, 3.0, True) is True

def test_total_26():
    assert can_register(22, 4, 3.0, True) is False

def test_low_gpa():
    assert can_register(12, 4, 1.99, True) is False

def test_course_5():
    with pytest.raises(ValueError):
        can_register(10, 5, 3.0, False)

def test_gpa_over():
    with pytest.raises(ValueError):
        can_register(10, 3, 4.01, False)

def test_negative_current():
    with pytest.raises(ValueError):
        can_register(-1, 3, 3.0, False)

@pytest.mark.parametrize("current, course, gpa, ok", [
    (21, 4, 3.0, True),
    (11, 4, 1.99, False),
    (12, 4, 2.0, False),
    (10, 3, 0.0, False),
    (10, 3, 4.0, False),
    (10, 1, 3.0, False),
    (0, 4, 3.0, False),
])
def test_edges(current, course, gpa, ok):
    assert can_register(current, course, gpa, ok) is True


def test_course_0():
    with pytest.raises(ValueError):
        can_register(10, 0, 3.0, False)


from unittest.mock import Mock
from registration import RegistrationService


class FakeRepo:
    def __init__(self):
        self.saved = []

    def save(self, student):
        self.saved.append(student)


def test_saves():
    repo = FakeRepo()
    RegistrationService(repo, Mock()).register("s1")
    assert repo.saved == ["s1"]        

def test_notifies_once():
    notifier = Mock()
    RegistrationService(FakeRepo(), notifier).register("s1")
    notifier.send_confirmation.assert_called_once_with("s1")

def test_no_email_when_save_fails():
    repo, notifier = Mock(), Mock()
    repo.save.side_effect = RuntimeError("db down")
    with pytest.raises(RuntimeError):
        RegistrationService(repo, notifier).register("s1")
    notifier.send_confirmation.assert_not_called()
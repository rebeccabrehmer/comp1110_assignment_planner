from project import add_assignment


def test_add_assignment(monkeypatch):
    """Test that an assignment is added correctly."""

    assignments = []

    inputs = iter([
        "Math Homework",
        "MATH 1100",
        "2026-12-10",
        "High"
    ])

    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    add_assignment(assignments)

    assert len(assignments) == 1
    assert assignments[0]["name"] == "Math Homework"
    assert assignments[0]["course"] == "MATH 1100"
    assert assignments[0]["due_date"] == "2026-12-10"
    assert assignments[0]["priority"] == "High"
    assert assignments[0]["completed"] == False

"""Pure functions: easy to test inside the pipeline."""


def letter_grade(score: float) -> str:
    if not 0 <= score <= 100:
        raise ValueError("score must be between 0 and 100")
    for minimum, letter in ((90, "A"), (80, "B"), (70, "C"), (60, "D")):
        if score >= minimum:
            return letter
    return "F"


def average(scores: list[float]) -> float:
    if not scores:
        raise ValueError("no scores")
    return round(sum(scores) / len(scores), 2)


def report(students: dict[str, list[float]]) -> list[dict]:
    """One row per student, best average first."""
    rows = [
        {"name": name, "average": average(scores), "grade": letter_grade(average(scores))}
        for name, scores in students.items()
    ]
    return sorted(rows, key=lambda row: row["average"], reverse=True)


def passed(row: dict) -> bool:
    """A student passes with any grade except F."""
    return row["grade"] != "F"


def summary(rows: list[dict]) -> dict:
    """Numbers shown above the table."""
    if not rows:
        return {"students": 0, "class_average": 0, "top": "-", "pass_rate": 0}
    return {
        "students": len(rows),
        "class_average": average([row["average"] for row in rows]),
        "top": max(rows, key=lambda row: row["average"])["name"],
        "pass_rate": round(100 * sum(passed(row) for row in rows) / len(rows)),
    }

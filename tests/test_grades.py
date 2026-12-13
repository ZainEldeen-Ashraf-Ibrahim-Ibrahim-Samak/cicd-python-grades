import pytest

from build import render
from grades.core import average, letter_grade, passed, report, summary


@pytest.mark.parametrize(
    "score, letter",
    [(100, "A"), (90, "A"), (89, "B"), (70, "C"), (60, "D"), (59, "F"), (0, "F")],
)
def test_letter_grade(score, letter):
    assert letter_grade(score) == letter


def test_score_out_of_range():
    with pytest.raises(ValueError):
        letter_grade(101)


def test_average():
    assert average([80, 90, 85]) == 85


def test_average_of_nothing():
    with pytest.raises(ValueError):
        average([])


def test_report_is_sorted():
    rows = report({"low": [50], "high": [99]})
    assert [row["name"] for row in rows] == ["high", "low"]


def test_page_escapes_names():
    page = render([{"name": "<script>", "average": 90, "grade": "A"}], "test", "abc", "1")
    assert "<script>" not in page


def test_passed():
    assert passed({"grade": "D"})
    assert not passed({"grade": "F"})


def test_summary():
    stats = summary(report({"low": [40], "high": [90]}))
    assert stats == {"students": 2, "class_average": 65, "top": "high", "pass_rate": 50}


def test_summary_of_nobody():
    assert summary([])["students"] == 0

from datetime import date
from fitness_grid.core import generate_week, monday_on_or_before


def test_monday_on_or_before():
    assert monday_on_or_before(date(2024, 7, 17)).isoformat() == "2024-07-15"


def test_generate_week_shape():
    w = generate_week(week_start=date(2024, 7, 15))
    assert len(w.days) == 7
    assert w.week_start == "2024-07-15"


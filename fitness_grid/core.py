import random
from datetime import date, timedelta
from typing import List

from .model import Activity, PlanDay, PlanWeek


DEFAULT_POOL = [
    ("Easy Run", 30, "easy"),
    ("Tempo Run", 40, "moderate"),
    ("Long Run", 75, "moderate"),
    ("Rest", 0, "easy"),  # zero duration denotes explicit rest day
    ("Yoga", 30, "easy"),
    ("Strength Upper", 35, "moderate"),
    ("Strength Lower", 35, "moderate"),
    ("Mobility", 20, "easy"),
    ("Cycling", 45, "moderate"),
]


def _to_iso(d: date) -> str:
    return d.isoformat()


def monday_on_or_before(d: date) -> date:
    return d - timedelta(days=(d.weekday()))


def generate_week(week_start: date, pool: List[tuple] | None = None, rng: random.Random | None = None) -> PlanWeek:
    rng = rng or random.Random()
    pool = pool or DEFAULT_POOL

    days: List[PlanDay] = []
    for i in range(7):
        day_date = week_start + timedelta(days=i)
        # heuristic: 0-2 activities, prefer one on weekdays, rest on one day
        count = rng.choices([0, 1, 2], weights=[1, 5, 2], k=1)[0]
        acts: List[Activity] = []
        for _ in range(count):
            name, dur, inten = rng.choice(pool)
            acts.append(Activity(name=name, duration_min=dur, intensity=inten))
        days.append(PlanDay(date=_to_iso(day_date), activities=acts))

    return PlanWeek(week_start=_to_iso(week_start), days=days)

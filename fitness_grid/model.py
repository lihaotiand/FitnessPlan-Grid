from dataclasses import dataclass
from typing import List


@dataclass
class Activity:
    name: str
    duration_min: int
    intensity: str  # easy|moderate|hard


@dataclass
class PlanDay:
    date: str  # ISO YYYY-MM-DD
    activities: List[Activity]


@dataclass
class PlanWeek:
    week_start: str  # Monday ISO YYYY-MM-DD
    days: List[PlanDay]


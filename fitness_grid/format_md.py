from .model import PlanWeek


def to_markdown(w: PlanWeek) -> str:
    lines = [f"# Week {w.week_start}"]
    for d in w.days:
        if not d.activities:
            lines.append(f"- {d.date}: Rest")
        else:
            acts = ", ".join([f"{a.name} ({a.duration_min}m)" for a in d.activities])
            lines.append(f"- {d.date}: {acts}")
    return "\n".join(lines) + "\n"


import argparse
import sys
from datetime import datetime
import random

from .core import generate_week, monday_on_or_before


def parse_args(argv):
    p = argparse.ArgumentParser(description="Generate a weekly fitness plan grid")
    p.add_argument("--week-start", help="ISO date within the desired week (YYYY-MM-DD)")
    p.add_argument("--seed", type=int, default=None, help="Random seed for reproducibility")
    p.add_argument("--markdown", action="store_true", help="Output markdown instead of plain text")
    return p.parse_args(argv)


def render_week(w):
    lines = []
    lines.append(f"Week starting {w.week_start}")
    lines.append("-" * 40)
    for d in w.days:
        if not d.activities:
            lines.append(f"{d.date}  —  Rest")
            continue
        acts = "; ".join([f"{a.name} ({a.duration_min}m, {a.intensity})" for a in d.activities])
        lines.append(f"{d.date}  —  {acts}")
    return "\n".join(lines)


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    args = parse_args(argv)
    seed = args.seed
    rng = random.Random(seed) if seed is not None else random.Random()

    when = datetime.fromisoformat(args.week_start).date() if args.week_start else datetime.utcnow().date()
    week_start = monday_on_or_before(when)
    w = generate_week(week_start=week_start, rng=rng)
    if args.markdown:
        from .format_md import to_markdown
        print(to_markdown(w), end="")
    else:
        print(render_week(w))


if __name__ == "__main__":
    main()

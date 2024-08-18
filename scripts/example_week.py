#!/usr/bin/env python3
from datetime import date
from fitness_grid.core import generate_week, monday_on_or_before
from fitness_grid.format_md import to_markdown


def main():
    start = monday_on_or_before(date(2024, 7, 15))
    w = generate_week(start)
    print(to_markdown(w))


if __name__ == "__main__":
    main()


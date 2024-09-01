# FitnessPlan Grid

A small solo project that generates weekly fitness plans on a simple grid. The aim is to practice iterative development with tiny commits and realistic project flow.

This repo includes a lightweight planner core, a CLI to print a weekly schedule, and room to expand (tracking, export, and basic tests).

## Goals
- Minimal dependencies
- Human-friendly CLI
- Extensible plan model (activities, intensity, duration)

## Quick peek
```
python -m fitness_grid.cli --seed 123 --week-start 2024-07-15
python -m fitness_grid.cli --seed 42 --week-start 2024-07-22 --markdown > week.md
```

## Roadmap (sketch)
- v0: baseline data model + CLI print
- v0.1: constraints (rest days, max weekly duration)
- v0.2: templates (strength, cardio, mixed)
- v0.3: export (markdown)
- v0.4: basic tests

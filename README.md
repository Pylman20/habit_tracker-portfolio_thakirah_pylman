# Habit Tracking Application (Phase 2 Portfolio)

A Python command-line habit tracking system built with modular architecture, lightweight JSON persistence, and pure functional analytics.

## Features
- **Object-Oriented Data Model**: `Habit` and `EventLog` classes tracking daily/weekly habits.
- **Pure Functional Analytics**: Dedicated modules for streak calculations without side effects.
- **JSON Persistence**: Auto-saves state on updates and reloads history on startup.
- **Predefined Fixtures**: Pre-loaded with 5 habits (Daily/Weekly) and 4 weeks (28 days) of continuous completion data.
- **Automated Testing**: Comprehensive unit tests covering broken streaks, date logic, and functional queries using `pytest`.

## Folder Structure
```text
habit_tracker/
├── models.py          # Habit domain model
├── storage.py         # JSON storage handler
├── analytics.py       # Pure FP analytics functions
├── manager.py         # HabitManager controller
├── cli.py             # Interactive Command-Line Interface
├── fixtures.json      # 5 habits + 4-week sample dataset
├── requirements.txt   # Dependencies
├── README.md          # Project documentation
└── tests/
    └── test_habits.py # Pytest test suite
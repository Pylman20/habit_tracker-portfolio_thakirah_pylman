# Habit Tracking Application Portfolio

Thakirah Pylman
Student ID: 92134071
International University of Applied Sciences
Portfolio (DLBDSOOFPP01) — Phase 3
Tutor: Tobias Barth 
Repository: https://github.com/Pylman20/habit_tracker-portfolio_thakirah_pylman

A Habit Tracking Application that is a modular command-line interface (CLI) program which was developed in Python to assist users in creating, tracking, and evaluating positive daily and weekly habits across multiple lifestyle categories. 

The application architecture effectively implements Object_oriented Programming for domain state management along with Functional Programming principles for side-effect-free streak analytics. The data persistence is maintained natively via JSON files, ensuring that the user progress and ISO-8601 completion logs survive between sessions.

The software also includes a pre-configured sample dataset which features 5 habits across different categories to assit users in effectively building habits throughout their everyday suited to their needs such as Fitness, Health, Reading, Study, and Religion which is populated with 4 weeks (28 days) of continuous completion history to allow immediate testing of streak calculation algorithms upon setup.


## Features
- **Object-Oriented Data Model**: `Habit` and `EventLog` classes tracking daily/weekly habits.
- **Pure Functional Analytics**: Dedicated modules for streak calculations without side effects.
- **JSON Persistence**: Auto-saves state on updates and reloads history on startup.
- **Predefined Fixtures**: Pre-loaded with 5 habits (Daily/Weekly) and 4 weeks (28 days) of continuous completion data.
- **Automated Testing**: Comprehensive unit tests covering broken streaks, date logic, and functional queries using `pytest`.

Technologies Used
Python 3.8+ As the main programming language and a standard library ecosystem including daytime and json.
JSON used for Native, human-readable data persistence (`habits.json`, `fixtures.json`)
Pytest for Automated unit testing framework 
Object-Oriented Programming (OOP) Domain modeling (`Habit`, `EventLog`, `HabitManager`) 
Functional Programming (FP) for Pure streak analytics and periodicity filtering in `analytics.py`.

Portfolio Requirements

Python version 3.8 or higher developed using Python standard libraries.
Package Manager: 'pip' to install the dependencies. 
Version Control: 'git' an optional feature for respitory management.

Installation & Setup
Clone the repository**:
   ```bash
   git clone https://github.com/Pylman20/habit_tracker-portfolio_thakirah_pylman.git
   cd habit_tracker

To create a virtual environment in Windows Powershell:python -m venv venv
venv\Scripts\activate

Linux & macOS: run the following command the terminal
python3 -m venv venv
source venv/bin/activate

To install required dependencies run the following command in the terminal: pip install -r requirements.txt

   To execute Automated unit tests:
   Run the test suit in the terminal using 'pystest':
   '''bash
   pytest
   '''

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


    Componet Responsibilities and Architecture:
    `models.py` Defines the core domain data models (`Habit`, `EventLog`) encapsulating the attributes, ISO-8601 timestamp completion logs, including serialization methods (`to_dict()`, `from_dict()`).
`storage.py` Handles reading from and writing to JSON files (`Storage` class), managing startup checks and automatic data saving.
analytics.py Implements pure functional programming analytics (`list_all()`, `filter_by_periodicity()`, streak evaluation) operating independently from storage drivers.
manager.pyImplements the `HabitManager` controller, connecting the CLI to domain models, executing check-offs, and triggering persistence updates [31-34].'cli.py' Renders the command-line menu loop, accepts user inputs, and displays analytical outputs.
`fixtures.json` Contains 5 pre-configured habits populated with a 4-week execution history for testing algorithms on initial startup.
`tests/test_habits.py` Automated test suite verifying domain instantiation, streak reset logic, date handling, and storage persistence.


System UML Diagrams 
classDiagram
    class CLI {
        -manager: HabitManager
        +display_main_menu()
        +handle_user_input()
        +show_analytics_menu()
    }
    class HabitManager {
        -habits: Dict[str, Habit]
        +create_habit(name, category, periodicity)
        +edit_habit(habit_id, kwargs)
        +delete_habit(habit_id)
        +mark_complete(habit_id)
        +load_predefined_fixtures()
    }
    class Habit {
        +habit_id: str
        +name: str
        +category: str
        +periodicity: str
        +target_frequency: int
        +unit: str
        +created_date: datetime
        +completion_history: List[datetime]
        +completion_streak: int
        +longest_streak: int
        +last_completed: datetime
        +complete_task()
        +reset_streak()
        +to_dict(): dict
        +from_dict(data): Habit
    }
    class EventLog {
        +event_id: str
        +habit_id: str
        +timestamp: datetime
    }
    class AnalyticsModule {
        +list_all(habits)
        +filter_by_periodicity(habits, period)
        +get_longest_streak_overall(habits)
        +get_longest_streak_for_habit(habit)
    }
    class Storage {
        +filepath: str
        +load_habits(): List[Habit]
        +save_habits(habits)
        +file_exists(): bool
    }

    CLI --> HabitManager : Uses
    HabitManager "1" *-- "*" Habit : Manages
    HabitManager --> AnalyticsModule : Passes data to
    HabitManager --> Storage : Persists via
``
 B. System Workflow Diagram
flowchart TD
    Start([Launch cli.py]) --> CheckStorage{Does habits.json exist?}
    CheckStorage -- No --> LoadFixtures[Hydrate memory from fixtures.json]
    CheckStorage -- Yes --> LoadSaved[Load saved user state from habits.json]
    LoadFixtures --> MainLoop[Display CLI Main Menu]
    LoadSaved --> MainLoop
    MainLoop --> SelectAction{Select Menu Option}
    SelectAction -- Check off / Add habit --> UpdateState[Mutate Habit instance state]
    UpdateState --> AutoSave[Auto-save state to habits.json]
    AutoSave --> MainLoop
    SelectAction -- Run Analytics --> QueryFP[Execute pure FP analytics in analytics.py]
    QueryFP --> DisplayOutput[Render metrics in CLI]
    DisplayOutput --> MainLoop
    SelectAction -- Exit --> End([Exit Application])
```

Quality Assurance & Testing Scope
The automated unit tests in `test_habits.py` covers the folowing:

1. Domain Instantiation which validates attribute creation for daily and weekly habit models.
2. Check-Off Timestamp Logging Verifies that completing a task appends an ISO-8601 timestamp and increments active streaks.
3. Broken Streak Reset Logic Tests that missing a 24-hour daily window or 7-day weekly window resets `completion_streak` to 0 while preserving `longest_streak` on a everyday basis.
4. Functional Analytics Calculations Asserts that `list_all()`, periodicity filters, and overall streak calculators produce the correct mathematical outputs.
5. JSON Persistence Integrity Verifies the dictionary serialization and the deserialization of cycles across storage reads and writes 

Possible Future Enchancemnts 

1. Transition from local JSON files to an SQLite / PostgreSQL database layer for relational queries and concurrency.
2. Graphical & Web Interface Expand beyond the CLI to a GUI desktop application (PyQt / Tkinter) or a web-based interactive dashboard (Streamlit).
3. Visual Analytics & Charting Integrate `matplotlib` / `seaborn` to render visual habit performance trends and compliance charts.
4. Automated Reminders & Exports Implement system notifications for pending habits and export capabilities to CSV and PDF formats.
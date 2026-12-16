"""
cli.py
------
Command-Line Interface for the Habit Tracking Application.
"""

import sys
from datetime import datetime
from manager import HabitManager
import analytics


def print_menu():
    print("\n==============================")
    print("      HABIT TRACKER CLI       ")
    print("==============================")
    print("1. List All Habits")
    print("2. Filter Habits by Period (Daily/Weekly)")
    print("3. Create New Habit")
    print("4. Check-off Habit")
    print("5. Delete Habit")
    print("6. Show Analytics (Streaks)")
    print("7. Exit")
    print("==============================")


def main():
    manager = HabitManager("fixtures.json")

    while True:
        print_menu()
        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            habits = analytics.get_all_habits(manager.habits)
            print(f"\n--- Tracked Habits ({len(habits)}) ---")
            for h in habits:
                print(f"[{h.habit_id}] {h.name} | Period: {h.periodicity} | Current Streak: {h.completion_streak} | Longest: {h.longest_streak}")

        elif choice == "2":
            period = input("Enter periodicity (Daily/Weekly): ").strip()
            filtered = analytics.get_habits_by_periodicity(manager.habits, period)
            print(f"\n--- {period.capitalize()} Habits ({len(filtered)}) ---")
            for h in filtered:
                print(f"[{h.habit_id}] {h.name} | Current Streak: {h.completion_streak}")

        elif choice == "3":
            name = input("Habit Name: ").strip()
            periodicity = input("Periodicity (Daily/Weekly): ").strip()
            unit = input("Unit (e.g. pages, minutes, liters): ").strip() or "times"
            freq = input("Target frequency number (default 1): ").strip()
            target_freq = int(freq) if freq.isdigit() else 1

            h = manager.add_habit(name, periodicity, target_freq, unit)
            print(f"\n✅ Created habit '{h.name}' with ID [{h.habit_id}]")

        elif choice == "4":
            target = input("Enter Habit ID or Name to check-off: ").strip()
            h = manager.check_off_habit(target)
            if h:
                print(f"\n🎉 Checked off '{h.name}'! Current streak: {h.completion_streak} days/weeks.")
            else:
                print("\n❌ Habit not found.")

        elif choice == "5":
            target = input("Enter Habit ID or Name to delete: ").strip()
            if manager.delete_habit(target):
                print(f"\n🗑️ Habit '{target}' deleted successfully.")
            else:
                print("\n❌ Habit not found.")

        elif choice == "6":
            habits = manager.habits
            longest_overall = analytics.get_longest_streak_overall(habits)
            top_habit = analytics.get_habit_with_longest_streak(habits)
            
            print("\n--- ANALYTICS DASHBOARD ---")
            print(f"Longest Streak Overall: {longest_overall} period(s)")
            if top_habit:
                print(f"Top Performing Habit: {top_habit.name} [{top_habit.periodicity}]")
            
            sub_choice = input("\nEnter Habit ID/Name for specific longest streak (or press Enter to skip): ").strip()
            if sub_choice:
                streak = analytics.get_longest_streak_for_habit(habits, sub_choice)
                if streak is not None:
                    print(f"Longest streak for '{sub_choice}': {streak}")
                else:
                    print("Habit not found.")

        elif choice == "7":
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
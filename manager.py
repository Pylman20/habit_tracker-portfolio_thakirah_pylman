"""
manager.py
----------
Controller module managing habit creation, check-offs, 
and persistence workflows.
"""

from typing import List, Optional
from datetime import datetime
from models import Habit
from storage import Storage


class HabitManager:
    """Coordinates Habit operations and storage synchronisation."""

    def __init__(self, storage_path: str = "fixtures.json"):
        self.storage = Storage(storage_path)
        self.habits: List[Habit] = self.storage.load_habits()

    def save(self) -> None:
        """Persists current state to JSON."""
        self.storage.save_habits(self.habits)

    def add_habit(
        self,
        name: str,
        periodicity: str,
        target_frequency: int = 1,
        unit: str = "times",
        habit_id: Optional[str] = None,
    ) -> Habit:
        """Creates a new Habit instance and saves it."""
        h_id = habit_id or f"h{len(self.habits) + 1}"
        new_habit = Habit(
            habit_id=h_id,
            name=name,
            periodicity=periodicity,
            target_frequency=target_frequency,
            unit=unit,
        )
        self.habits.append(new_habit)
        self.save()
        return new_habit

    def delete_habit(self, habit_id_or_name: str) -> bool:
        """Deletes a habit by ID or name."""
        target = habit_id_or_name.lower()
        initial_len = len(self.habits)
        self.habits = [
            h for h in self.habits 
            if h.habit_id.lower() != target and h.name.lower() != target
        ]
        if len(self.habits) < initial_len:
            self.save()
            return True
        return False

    def check_off_habit(
        self, habit_id_or_name: str, timestamp: Optional[datetime] = None
    ) -> Optional[Habit]:
        """Logs a completion event for a habit."""
        target = habit_id_or_name.lower()
        for h in self.habits:
            if h.habit_id.lower() == target or h.name.lower() == target:
                h.check_off(timestamp)
                self.save()
                return h
        return None

    def get_habit(self, habit_id_or_name: str) -> Optional[Habit]:
        """Finds a habit by ID or name."""
        target = habit_id_or_name.lower()
        for h in self.habits:
            if h.habit_id.lower() == target or h.name.lower() == target:
                return h
        return None
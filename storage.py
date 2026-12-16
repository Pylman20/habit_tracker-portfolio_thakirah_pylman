"""
storage.py
----------
Persistence module for saving and loading habit data from JSON storage.
"""

import json
import os
from typing import List
from models import Habit


class Storage:
    """Handles loading and saving Habit instances to a JSON file."""

    def __init__(self, filepath: str = "fixtures.json"):
        self.filepath = filepath

    def load_habits(self) -> List[Habit]:
        """Loads habit records from JSON and converts them into Habit instances."""
        if not os.path.exists(self.filepath):
            return []

        with open(self.filepath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                return [Habit.from_dict(item) for item in data]
            except json.JSONDecodeError:
                return []

    def save_habits(self, habits: List[Habit]) -> None:
        """Saves a list of Habit instances to the JSON storage file."""
        data = [habit.to_dict() for habit in habits]
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
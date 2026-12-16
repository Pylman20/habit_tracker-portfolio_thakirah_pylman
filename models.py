"""
models.py
---------
Domain models for the Habit Tracking Application.
Defines the Habit class and completion tracking structures.
"""

from datetime import datetime, date
from typing import List, Optional, Dict, Any


class Habit:
    """
    Represents an individual habit with periodicity, target goals, 
    and historical completion logs.
    """

    def __init__(
        self,
        habit_id: str,
        name: str,
        periodicity: str,  # "Daily" or "Weekly"
        target_frequency: int = 1,
        unit: str = "times",
        created_date: Optional[str] = None,
        completion_history: Optional[List[str]] = None,
        completion_streak: int = 0,
        longest_streak: int = 0,
        last_completed: Optional[str] = None,
    ):
        self.habit_id = habit_id
        self.name = name
        self.periodicity = periodicity.capitalize()
        self.target_frequency = target_frequency
        self.unit = unit
        
        self.created_date = created_date or datetime.now().isoformat()
        self.completion_history = completion_history or []
        self.completion_streak = completion_streak
        self.longest_streak = longest_streak
        self.last_completed = last_completed

    def check_off(self, timestamp: Optional[datetime] = None) -> None:
        """Logs a completion event and updates streak tracking."""
        ts = (timestamp or datetime.now()).isoformat()
        self.completion_history.append(ts)
        self.last_completed = ts
        self.update_streaks()

    def update_streaks(self) -> None:
        """Recalculates completion_streak and longest_streak based on periodicity."""
        if not self.completion_history:
            self.completion_streak = 0
            return

        dates = sorted({datetime.fromisoformat(ts).date() for ts in self.completion_history})
        
        if self.periodicity == "Daily":
            today = date.today()
            last_date = dates[-1]
            
            if (today - last_date).days > 1:
                self.completion_streak = 0
            else:
                streak = 1
                for i in range(len(dates) - 1, 0, -1):
                    if (dates[i] - dates[i - 1]).days == 1:
                        streak += 1
                    else:
                        break
                self.completion_streak = streak

            temp_streak = 1
            max_streak = 1
            for i in range(1, len(dates)):
                if (dates[i] - dates[i - 1]).days == 1:
                    temp_streak += 1
                else:
                    temp_streak = 1
                max_streak = max(max_streak, temp_streak)

            self.longest_streak = max(self.longest_streak, max_streak)

        elif self.periodicity == "Weekly":
            weeks = sorted({d.isocalendar()[:2] for d in dates})
            if not weeks:
                self.completion_streak = 0
                return

            current_streak = 1
            for i in range(len(weeks) - 1, 0, -1):
                prev_yr, prev_wk = weeks[i - 1]
                curr_yr, curr_wk = weeks[i]
                if (curr_yr == prev_yr and curr_wk - prev_wk == 1) or \
                   (curr_yr - prev_yr == 1 and prev_wk >= 52 and curr_wk == 1):
                    current_streak += 1
                else:
                    break

            temp_streak = 1
            max_streak = 1
            for i in range(1, len(weeks)):
                prev_yr, prev_wk = weeks[i - 1]
                curr_yr, curr_wk = weeks[i]
                if (curr_yr == prev_yr and curr_wk - prev_wk == 1) or \
                   (curr_yr - prev_yr == 1 and prev_wk >= 52 and curr_wk == 1):
                    temp_streak += 1
                else:
                    temp_streak = 1
                max_streak = max(max_streak, temp_streak)

            self.completion_streak = current_streak
            self.longest_streak = max(self.longest_streak, max_streak)

    def to_dict(self) -> Dict[str, Any]:
        """Serializes Habit instance to dictionary."""
        return {
            "habit_id": self.habit_id,
            "name": self.name,
            "periodicity": self.periodicity,
            "target_frequency": self.target_frequency,
            "unit": self.unit,
            "created_date": self.created_date,
            "completion_history": self.completion_history,
            "completion_streak": self.completion_streak,
            "longest_streak": self.longest_streak,
            "last_completed": self.last_completed,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Habit":
        """Reconstructs Habit instance from dictionary."""
        return cls(**data)
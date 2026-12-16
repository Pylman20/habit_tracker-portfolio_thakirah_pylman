"""
analytics.py
------------
Functional Analytics module.
Contains pure functions for computing habit statistics and streaks.
"""

from typing import List, Optional
from models import Habit


def get_all_habits(habits: List[Habit]) -> List[Habit]:
    """Pure function: returns a list of all currently tracked habits."""
    return list(habits)


def get_habits_by_periodicity(habits: List[Habit], periodicity: str) -> List[Habit]:
    """Pure function: filters habits by periodicity ('Daily' or 'Weekly')."""
    target = periodicity.capitalize()
    return [h for h in habits if h.periodicity == target]


def get_longest_streak_overall(habits: List[Habit]) -> int:
    """Pure function: returns the maximum longest streak across all habits."""
    if not habits:
        return 0
    return max(h.longest_streak for h in habits)


def get_longest_streak_for_habit(habits: List[Habit], habit_id_or_name: str) -> Optional[int]:
    """Pure function: returns the longest streak for a specific habit by ID or name."""
    for h in habits:
        if h.habit_id == habit_id_or_name or h.name.lower() == habit_id_or_name.lower():
            return h.longest_streak
    return None


def get_habit_with_longest_streak(habits: List[Habit]) -> Optional[Habit]:
    """Pure function: returns the Habit instance with the highest overall streak."""
    if not habits:
        return None
    return max(habits, key=lambda h: h.longest_streak)
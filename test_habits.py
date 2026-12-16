"""
test_habits.py
--------------
Unit tests for Habit tracker functionality and analytics using pytest.
"""

import pytest
from datetime import datetime, timedelta
from models import Habit
import analytics


@pytest.fixture
def sample_habits():
    """Fixture providing daily and weekly habits for testing."""
    h1 = Habit(habit_id="t1", name="Daily Test", periodicity="Daily")
    h2 = Habit(habit_id="t2", name="Weekly Test", periodicity="Weekly")
    return [h1, h2]


def test_habit_creation(sample_habits):
    h1 = sample_habits[0]
    assert h1.name == "Daily Test"
    assert h1.periodicity == "Daily"
    assert h1.completion_streak == 0


def test_daily_streak_calculation():
    h = Habit(habit_id="t1", name="Daily Habit", periodicity="Daily")
    today = datetime.now()
    
    # Check off yesterday and today
    h.check_off(today - timedelta(days=1))
    h.check_off(today)
    
    assert h.completion_streak == 2
    assert h.longest_streak == 2


def test_broken_daily_streak():
    h = Habit(habit_id="t1", name="Daily Habit", periodicity="Daily")
    today = datetime.now()
    
    # Check off 5 days ago (gap breaks streak)
    h.check_off(today - timedelta(days=5))
    
    assert h.completion_streak == 0


def test_analytics_pure_functions(sample_habits):
    sample_habits[0].longest_streak = 5
    sample_habits[1].longest_streak = 2
    
    daily_only = analytics.get_habits_by_periodicity(sample_habits, "Daily")
    assert len(daily_only) == 1
    assert daily_only[0].name == "Daily Test"
    
    longest = analytics.get_longest_streak_overall(sample_habits)
    assert longest == 5
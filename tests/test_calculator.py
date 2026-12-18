"""Unit tests for the ShiftTrack calculator module."""

import pytest

from src.calculator import (
    calculate_hours,
    deduct_break,
    calculate_pay
)


def test_normal_shift():
    """A standard day shift is calculated correctly."""
    assert calculate_hours("06:30", "15:00") == 8.5


def test_short_shift():
    """A shorter shift is calculated correctly."""
    assert calculate_hours("07:30", "14:30") == 7


def test_overnight_shift():
    """A shift that crosses midnight is calculated correctly."""
    assert calculate_hours("22:00", "06:00") == 8


def test_unpaid_break():
    """An unpaid break is deducted from paid hours."""
    assert deduct_break(8.5, 15) == 8.25


def test_no_break():
    """A zero-minute break leaves hours unchanged."""
    assert deduct_break(8, 0) == 8


def test_daily_pay():
    """Daily pay is hours multiplied by the hourly rate."""
    assert calculate_pay(8, 14.15) == pytest.approx(113.20)


def test_weekly_pay():
    """Weekly pay is calculated from total weekly hours."""
    assert calculate_pay(39.75, 14.15) == pytest.approx(562.4625)


def test_invalid_time():
    """An invalid time raises ValueError."""
    with pytest.raises(ValueError):
        calculate_hours("25:00", "15:00")


def test_negative_break():
    """A negative break raises ValueError."""
    with pytest.raises(ValueError):
        deduct_break(8, -15)


def test_excessive_break():
    """A break longer than the shift raises ValueError."""
    with pytest.raises(ValueError):
        deduct_break(8, 600)


def test_negative_hourly_rate():
    """A negative hourly rate raises ValueError."""
    with pytest.raises(ValueError):
        calculate_pay(8, -14.15)

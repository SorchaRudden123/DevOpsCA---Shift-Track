"""
ShiftTrack - Work Hours and Pay Calculator.

This module will contain functions for calculating
working hours, unpaid breaks and employee earnings.
"""

from datetime import datetime, timedelta


def calculate_hours(start_time, finish_time):
    """Calculate the duration of a working shift."""

    start = datetime.strptime(start_time, "%H:%M")
    finish = datetime.strptime(finish_time, "%H:%M")

    # Handle overnight shifts
    if finish < start:
        finish += timedelta(days=1)

    duration = finish - start

    return duration.total_seconds() / 3600


def main():
    print("Welcome to ShiftTrack")
    print("Work Hours and Pay Calculator")

    start = input("Enter shift start time (HH:MM): ")
    finish = input("Enter shift finish time (HH:MM): ")

    hours = calculate_hours(start, finish)

    print(f"Total working hours: {hours:.2f}")


if __name__ == "__main__":
    main()

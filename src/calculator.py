"""
ShiftTrack - Work Hours and Pay Calculator.

This module will contain functions for calculating
working hours, unpaid breaks and employee earnings.
"""

from datetime import datetime, timedelta
from math import isfinite


def calculate_hours(start_time, finish_time):
    """Calculate total shift duration."""
    start = datetime.strptime(start_time, "%H:%M")
    finish = datetime.strptime(finish_time, "%H:%M")

    if finish < start:
        finish += timedelta(days=1)

    return (finish - start).total_seconds() / 3600


def deduct_break(hours, break_minutes):
    """Deduct unpaid breaks from working hours."""
    if not isfinite(break_minutes) or break_minutes < 0:
        raise ValueError("Break must be a positive number or zero.")

    if break_minutes > hours * 60:
        raise ValueError("Break cannot exceed shift duration.")

    return hours - (break_minutes / 60)


def calculate_pay(hours, hourly_rate):
    """Calculate earnings for a shift."""
    if not isfinite(hourly_rate) or hourly_rate < 0:
        raise ValueError("Hourly rate cannot be negative or invalid.")

    return hours * hourly_rate


def main():
    """Run the interactive ShiftTrack pay calculator."""
    print("Welcome to ShiftTrack")
    print("Work Hours and Pay Calculator")

    while True:
        try:
            hourly_rate = float(input("Enter hourly rate: EUR "))

            if not isfinite(hourly_rate) or hourly_rate <= 0:
                raise ValueError("Hourly rate must be greater than zero.")

            shifts = int(input("Enter number of shifts: "))

            if shifts <= 0:
                raise ValueError("Enter at least one shift.")

            break

        except ValueError as error:
            print(f"Invalid input: {error}")
            print("Please try again.")

    total_hours = 0
    total_pay = 0

    for day in range(shifts):
        print(f"\nShift {day + 1}")

        while True:
            try:
                start = input("Enter start time (HH:MM): ")
                finish = input("Enter finish time (HH:MM): ")
                break_minutes = float(input("Unpaid break (minutes): "))

                hours = calculate_hours(start, finish)
                paid_hours = deduct_break(hours, break_minutes)
                daily_pay = calculate_pay(paid_hours, hourly_rate)

                total_hours += paid_hours
                total_pay += daily_pay

                print(f"Paid hours: {paid_hours:.2f}")
                print(f"Daily earnings: EUR {daily_pay:.2f}")

                break

            except ValueError as error:
                print(f"Invalid input: {error}")
                print("Please try again.")

    print("\n--- Weekly Earnings Summary ---")
    print(f"Total shifts: {shifts}")
    print(f"Total paid hours: {total_hours:.2f}")
    print(f"Total gross earnings: EUR {total_pay:.2f}")


if __name__ == "__main__":
    main()

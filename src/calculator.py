"""
ShiftTrack - Work Hours and Pay Calculator.

This module will contain functions for calculating
working hours, unpaid breaks and employee earnings.
"""

from datetime import datetime, timedelta


def calculate_hours(start_time, finish_time):
    """Calculate total shift duration."""
    start = datetime.strptime(start_time, "%H:%M")
    finish = datetime.strptime(finish_time, "%H:%M")

    if finish < start:
        finish += timedelta(days=1)

    return (finish - start).total_seconds() / 3600


def deduct_break(hours, break_minutes):
    """Deduct unpaid breaks from working hours."""
    return hours - (break_minutes / 60)


def calculate_pay(hours, hourly_rate):
    """Calculate earnings for a shift."""
    return hours * hourly_rate


def main():
    print("Welcome to ShiftTrack")
    print("Work Hours and Pay Calculator")

    hourly_rate = float(input("Enter hourly rate: EUR "))
    shifts = int(input("Enter number of shifts: "))

    total_hours = 0
    total_pay = 0

    for day in range(shifts):
        print(f"\nShift {day + 1}")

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

    print("\n--- Weekly Earnings Summary ---")
    print(f"Total shifts: {shifts}")
    print(f"Total paid hours: {total_hours:.2f}")
    print(f"Total gross earnings: EUR {total_pay:.2f}")


if __name__ == "__main__":
    main()

    main()

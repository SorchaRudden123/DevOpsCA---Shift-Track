# ShiftTrack - Application Design

## 1. Introduction

This document outlines the proposed design and structure
of the ShiftTrack application.

## 2. Application Architecture

ShiftTrack will be developed as a command-line application
using Python.

The application will consist of three main components:

- Input: Collect working hours, breaks and hourly pay.
- Processing: Validate input and calculate earnings.
- Output: Display daily and weekly earnings.

## 3. Application Workflow

1. The user starts the application.
2. The user enters their hourly pay rate.
3. The user enters their shift start and finish times.
4. The user enters their unpaid break duration.
5. The application validates the input.
6. The application calculates paid working hours.
7. The application calculates gross earnings.
8. The user can enter additional shifts.
9. The application displays a weekly summary.

## 4. Proposed Functions

| Function | Purpose |
| --- | --- |
| calculate_hours() | Calculate shift duration |
| deduct_break() | Deduct unpaid breaks |
| calculate_daily_pay() | Calculate daily earnings |
| calculate_weekly_pay() | Calculate weekly earnings |
| validate_input() | Validate user input |
| display_summary() | Display earnings summary |

## 5. Calculation Example

Shift start: 06:30
Shift finish: 15:00
Unpaid break: 15 minutes
Hourly rate: EUR 14.15

Total shift duration: 8.5 hours
Paid working hours: 8.25 hours
Daily gross earnings: EUR 116.74

## 6. Error Handling

The application will handle:

- Invalid time formats.
- Negative hourly pay rates.
- Negative break durations.
- Breaks longer than the shift.
- Missing or incorrect input.
- Shifts that finish after midnight.

## 7. Testing Strategy

Pytest will be used to create automated unit tests.

Tests will cover working hours, unpaid breaks,
daily earnings, weekly earnings, overnight shifts
and invalid user input.

GitHub Actions will automatically execute the tests
when changes are pushed or pull requests are created.

## 8. Version Control Strategy

The main branch will contain stable code.

Feature branches will be created for individual
development tasks and merged through pull requests.

GitHub Issues will be linked to relevant development
tasks and closed when their requirements are completed.

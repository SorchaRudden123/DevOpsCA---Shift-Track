# Security Policy

## Overview

ShiftTrack aims to provide secure and reliable experiance for calculationg empoylee working hours and earnings.

Security is considered throughout the development process to protect user information and ensure accurate calculations

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0     | Planned   |
| 0.2     | Development |
| 0.1     | Development |

## Reporting a Vulnerability

If a security vulnerability is discovered, please report it privately to the repository owner.

The report should include :
- A description of the issues.
- Steps to reproduce the issues.
- The potential impact of the issues.
- Screenshots or examples, if avaliable.

## Security Measures

The following security measures will be implemented: 

- Validation of user input.
- Prevention of negative hourly pay rates.
- Validation of shift start and finish times.
- Prevention of invalid break durations.
- Safe handling of user information.
- Automated testing using Pytest.
- Dependency monitoring using Dependabot and pip-audit.
- Static security analysis using Bandit and CodeQL (GitHub Actions).
- Regular review of security issues.

## Data Privacy

ShiftTrack is designed to calculate working hours and gross earnings without requiring personal employee information.

Passwords, credentials and sensitive information must not be committed to the GitHub repository.

## Security Updates

Identified issues will be reviewed, prioritised and resolved where possible. 

Security fixes will be documented and tester before being merged into the main branch.

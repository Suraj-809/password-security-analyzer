# Password Security Analyzer

A beginner-friendly Python project that analyzes a **fictional test password** using its length, character types, and a theoretical entropy estimate.

## Features

- Calculates password length
- Estimates the character pool based on character types
- Calculates theoretical entropy in bits
- Includes automated unit tests

## Requirements

- Python 3.12 or later

## Run the program

From the project directory, run:

```bash
python -m src.main
```

When prompted, enter a **fictional test password only**. Do not enter real or reused passwords.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Important note

The entropy value is a simplified theoretical estimate. It assumes characters are selected independently and uniformly from the detected character pool. Human-chosen passwords may be much less unpredictable than this estimate suggests, so the result is not a guarantee of password security.

This project is for educational purposes and should not be used to assess real passwords.

## Educational heuristic

This project uses a simplified heuristic to estimate password characteristics.
Its entropy calculation assumes characters are selected independently and
uniformly from the detected character pool. Real, human-chosen passwords may
be much less predictable.

The results are for learning and demonstration only. They do not guarantee
that a password is secure. Do not enter real or reused passwords.

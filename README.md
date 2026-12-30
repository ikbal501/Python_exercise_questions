# Python Practice Programs

This repository contains two beginner-friendly Python console programs
built to practice loops, conditionals, random number generation, type
conversion, and string handling.

## 1. Number Guessing Game

A simple game in which the program generates a random integer between
**1 and 10**. The user keeps guessing until they find the correct
number.

### Concepts used

-   `random.randint()` for random number generation
-   `while` loop to repeat guesses
-   `if`, `elif`, and `else` for comparing the guess
-   Counter variable to track the number of attempts
-   `break` to stop the loop when the guess is correct
-   `input()` and `int()` for reading and converting user input

### Code

``` python
import random

random_num = random.randint(1, 10)
count = 0

while True:
    guess_num = int(input("Guess any number from 1 to 10: "))
    count += 1

    if guess_num == random_num:
        print(f"You guessed it right in {count} attempt(s)!")
        break
    elif guess_num < random_num:
        print("Try higher.")
    else:
        print("Try a little lower.")
```

### How to play

1.  Run the program.
2.  Enter a number between 1 and 10.
3.  The program tells you whether to guess higher or lower.
4.  Keep guessing until you find the correct number.
5.  The program displays how many attempts you took.

## 2. OTP Generator

Generates a **6-digit OTP** using unique digits. The program uses
Python's `secrets` module for cryptographically secure random number
generation.

### Concepts used

-   `secrets.randbelow()` to generate a secure random digit from 0 to 9
-   `while` loop to keep generating digits until six unique digits are
    collected
-   `set` to track digits that have already been used
-   `in` operator to check for duplicates
-   `str()` and string concatenation to build the OTP while preserving
    digit order and leading zeros

### Code

``` python
import secrets

otp_digits = set()
otp = ""

while len(otp_digits) < 6:
    digit = str(secrets.randbelow(10))

    if digit not in otp_digits:
        otp_digits.add(digit)
        otp += digit

print(otp)
```

### How it works

1.  An empty set stores the digits already selected.
2.  An empty string stores the OTP in the order digits are generated.
3.  `secrets.randbelow(10)` generates a digit from 0 through 9.
4.  If the digit is not already in the set, it is added to both the set
    and the OTP string.
5.  The loop stops when the set contains six unique digits.
6.  The OTP is printed as a string, so a leading zero is preserved.

**Note:** Because the OTP contains six unique digits chosen from 0--9,
it cannot contain repeated digits. This is a practice exercise; a
production authentication system also needs secure OTP storage, expiry,
rate limiting, and verification controls.

## Requirements

-   Python 3.6 or later
-   No third-party packages required (`random` and `secrets` are part of
    Python's standard library)

## Run the programs

Save each program in a `.py` file, then run it from a terminal:

``` bash
python filename.py
```

Replace `filename.py` with the name of the Python file you want to run.

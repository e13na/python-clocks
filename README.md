# Python Clocks

Seven clocks and displays in Python, from a school NSI project (2025) built with a teammate.

| File | What it shows |
|---|---|
| `un_digit.py` | One seven-segment digit. Press a key from 0 to 9 to display it. |
| `heure_actuelle.py` | The current time as HH:MM:SS on seven-segment digits. |
| `compte_a_rebours.py` | A countdown. Enter a number of seconds when it starts. |
| `horloge_binaire.py` | A binary clock: each digit is a column of 4 circles (white = 1). |
| `horloge_fibonacci.py` | A Fibonacci clock: squares of size 1, 1, 2, 3, 5. Red = hours, green = minutes, blue = both. |
| `horloge_turing.py` | Bonus: hours, minutes and seconds written in 6-bit binary. |
| `horloge_modulo_12.py` | Bonus: the time on seven-segment digits in 12-hour format (modulo 12). |

`sept_segments.py` holds the shared code that draws a seven-segment digit.

## Run it

Python 3 with tkinter (included with the python.org installer). No other packages needed.

    python3 horloge_binaire.py

Each file also has `assert` tests that run when it starts.

## About this code

The original code (written with p5) was lost. This version was rebuilt in December 2026 from the project's screenshots, slides and README, with help from Claude, and uses tkinter instead of p5. The screenshots of the original program are in this repo.

## Python Rush Assignments

This repository contains my solutions to the **Rush** Python technical test.  
Each assignment implements a `rush(x, y)` function that prints a rectangle pattern
to standard output using mentioned characters in the 5 assignments.

### Structure

- `rush-1-1/`
  - `rush.py` – rectangle with `o`, `-`, and `|`
- `rush-1-2/`
  - `rush.py` – rectangle with `/`, `\`, `*`; single row/column are all `*`
- `rush-1-3/`
  - `rush.py` – rectangle with corners `A` (top), `C` (bottom), sides `B`
- `rush-1-4/`
  - `rush.py` – rectangle with `A` on left corners, `C` on right corners, sides `B`
- `rush-1-5/`
  - `rush.py` – A at diagonal corner, C at antidiagonal corners, and Brectangle with `A` `C` corners and edges `B`

### Constraints

- Language: **Python 3**
- Only `print()` is used for output.
- Invalid sizes (`x <= 0` or `y <= 0`) print `Invalid size` to **stderr** and return.


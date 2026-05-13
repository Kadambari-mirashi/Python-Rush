import sys

def rush(x, y):
    """
    Display a rectangular pattern based on x (width) and y (height)
    Rush 1-1: o and - and |

    Args:
      x (int): Width of the rectangle
      y (int): Height of the rectangle
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if y == 1:
        if x == 1:
            print("o")
        else:
            print("o" + "-" * (x - 2) + "o")
        return
    
    if x == 1:
        print("o")
        for _ in range(y - 2):
            print("|")
        print("o")
        return

    top_bottom = "o" + "-" * (x - 2) + "o"
    sides = "|" + " " * (x - 2) + "|"
    
    print(top_bottom)
    for _ in range(y - 2):
        print(sides)
    print(top_bottom)
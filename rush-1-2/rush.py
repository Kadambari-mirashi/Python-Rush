import sys

def rush(x, y):
    """
    Display a rectangular pattern based on x (width) and y (height)
    Rush 1-2: * and / and \\ and if x or y is 1, print all stars

    Args:
      x (int): Width of the rectangle
      y (int): Height of the rectangle
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1:
        for _ in range(y):
            print("*")
        return
    
    if y == 1:
        print("*" * x)
        return

    top = "/" + "*" * (x - 2) + "\\" 
    bottom = "\\" + "*" * (x - 2) + "/"
    sides = "*" + " " * (x - 2) + "*"       

    print(top)
    for _ in range(y - 2):
        print(sides)
    print(bottom)

import sys

def rush(x, y):
    """
    Display a rectangular pattern based on x (width) and y (height)
    Rush 1-4: A for left top and bottom corner, C for right top and bottom corners, and B for sides

    Args:
      x (int): Width of the rectangle
      y (int): Height of the rectangle
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    if x == 1:
        for _ in range(y):
            print("B")
        return
    
    if y == 1:
        print("B" * x)
        return

    top = "A" + (x - 2) *"B" + "C" 
    bottom = "A" + (x - 2) * "B" + "C"
    sides = "B" + (x - 2) * " " + "B"       

    print(top)
    for _ in range(y - 2):
        print(sides)
    print(bottom)

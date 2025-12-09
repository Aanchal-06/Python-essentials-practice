import math

def calculate_area(shape, *args):
    if shape == "circle":
        radius = args[0]
        return math.pi * radius * radius
    elif shape == "rectangle":
        length, width = args
        return length * width
    elif shape == "triangle":
        base, height = args
        return 0.5 * base * height
    else:
        return "Invalid shape"

print("Area of circle:", calculate_area("circle", 5))
print("Area of rectangle:", calculate_area("rectangle", 4, 6))
print("Area of triangle:", calculate_area("triangle", 5, 8))

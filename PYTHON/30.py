square = lambda a: a * a
rectangle = lambda l, b: l * b
triangle = lambda b, h: 0.5 * b * h

s = float(input("Enter side of square: "))
l = float(input("Enter length of rectangle: "))
w = float(input("Enter breadth of rectangle: "))
base = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))

print("Area of Square:", square(s))
print("Area of Rectangle:", rectangle(l, w))
print("Area of Triangle:", triangle(base, height))

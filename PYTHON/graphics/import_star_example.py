# Example of importing all names from a module.
from graphics.rectangle import *

length = float(input("Enter length: "))
width = float(input("Enter width: "))

print("Rectangle Area:", area(length, width))
print("Rectangle Perimeter:", perimeter(length, width))

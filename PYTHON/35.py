class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def __lt__(self, other):
        return self.area() < other.area()

l1 = float(input("Enter length of first rectangle: "))
w1 = float(input("Enter width of first rectangle: "))

l2 = float(input("Enter length of second rectangle: "))
w2 = float(input("Enter width of second rectangle: "))

r1 = Rectangle(l1, w1)
r2 = Rectangle(l2, w2)

print("Area of first rectangle:", r1.area())
print("Area of second rectangle:", r2.area())

if r1 < r2:
    print("Second rectangle has greater area")
elif r2 < r1:
    print("First rectangle has greater area")
else:
    print("Both rectangles have equal area")

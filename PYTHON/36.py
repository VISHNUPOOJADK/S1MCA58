from graphics.rectangle import area as rect_area, perimeter as rect_perimeter
from graphics.circle import area as circle_area, perimeter as circle_perimeter
from graphics._3D_graphics.cuboid import surface_area as cuboid_surface_area, volume as cuboid_volume
from graphics._3D_graphics.sphere import surface_area as sphere_surface_area, volume as sphere_volume

print("Enter the length and breadth of the rectangle:")
length = float(input("Length: "))
breadth = float(input("Breadth: "))
print("Rectangle Area:", rect_area(length, breadth))
print("Rectangle Perimeter:", rect_perimeter(length, breadth))

print("\nEnter the radius of the circle:")
radius = float(input("Radius: "))
print("Circle Area:", circle_area(radius))
print("Circle Perimeter:", circle_perimeter(radius))

print("\nEnter the dimensions of the cuboid:")
length = float(input("Length: "))
width = float(input("Width: "))
height = float(input("Height: "))
print("Cuboid Surface Area:", cuboid_surface_area(length, width, height))
print("Cuboid Volume:", cuboid_volume(length, width, height))

print("\nEnter the radius of the sphere:")
radius = float(input("Radius: "))
print("Sphere Surface Area:", sphere_surface_area(radius))
print("Sphere Volume:", sphere_volume(radius))

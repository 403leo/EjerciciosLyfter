from Circle import Circle
from Square import Square
from Rectangle import Rectangle


# define the shapes with their respective dimensions
circle = Circle(5)
square = Square(4)
rectangle = Rectangle(6, 3)

# show the area and perimeter of each shape
print("Circle")
print("Area:", circle.calculate_area())
print("Perimeter:", circle.calculate_perimeter())

print("\nSquare")
print("Area:", square.calculate_area())
print("Perimeter:", square.calculate_perimeter())

print("\nRectangle")
print("Area:", rectangle.calculate_area())
print("Perimeter:", rectangle.calculate_perimeter())
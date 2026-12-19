from Shape import Shape

class Rectangle (Shape):

    def __init__(self, base, height):
        super().__init__()
        # attributes necessary for the calculations
        self.base = base
        self.height = height

    def calculate_perimeter(self):
        return 2 * (self.base + self.height)

    def calculate_area(self):
        return self.base * self.height

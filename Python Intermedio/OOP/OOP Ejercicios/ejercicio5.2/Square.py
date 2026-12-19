from Shape import Shape

class Square (Shape):

    def __init__(self, side):
        super().__init__()
        # attributes necessary for the calculations
        self.side = side

    def calculate_perimeter(self):
        return 4 * self.side

    def calculate_area(self):
        return self.side ** 2


    
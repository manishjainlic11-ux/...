class Circle:
    def __init__(self, r):
        self.r = r

    def get_area(self):
        return 3.14 * self.r * self.r

    def get_perimeter(self):
        return 2 * 3.14 * self.r

c1 = Circle(7)
print(c1.get_area())
print(c1.get_perimeter())

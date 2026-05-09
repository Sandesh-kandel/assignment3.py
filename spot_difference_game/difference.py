class Difference:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.found = False

    def contains_point(self, px, py):
        return (
            self.x <= px <= self.x + self.w and
            self.y <= py <= self.y + self.h
        )
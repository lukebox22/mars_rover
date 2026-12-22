class Rover:
    def __init__(self, x, y, heading):
        self.x = x
        self.y = y
        self.heading = heading

    def position(self):
        return self.x, self.y

    def get_heading(self):
        return self.heading

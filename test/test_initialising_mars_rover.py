import unittest


class Rover:
    def __init__(self, x, y):
        self.y = y
        self.x = x

    def position(self):
        return self.x, self.y


class InitialisingMarsRover(unittest.TestCase):
    def test_initialisation_at_given_position(self):
        rover = Rover(2, 3)
        
        self.assertEqual((2, 3), rover.position())  # add assertion here


if __name__ == '__main__':
    unittest.main()

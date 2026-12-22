import unittest

from src.rover import Rover


class InitialisingMarsRover(unittest.TestCase):
    def test_initialisation_at_given_position(self):
        rover = Rover(2, 3)
        
        self.assertEqual((2, 3), rover.position())  # add assertion here


if __name__ == '__main__':
    unittest.main()

import unittest

from src.rover import Rover


class InitialisingMarsRover(unittest.TestCase):
    def test_initialisation_at_given_position(self):
        rover = Rover(2, 3, 'N')
        
        self.assertEqual((2, 3), rover.get_position())  # add assertion here

    def test_initialisation_in_a_given_direction(self):
        rover = Rover(2, 3, 'N')
        self.assertEqual('N', rover.get_heading())


if __name__ == '__main__':
    unittest.main()

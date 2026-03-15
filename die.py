"""
die.py
module defines the Die class, which represents a die with a changable number of sides.
"""
import random

class Die:
    """
    class representing a die with a specified number of sides.
    """
    def __init__(self, sides=6):
        """
        Initializes the die with the given number of sides (default of 6)
        """
        self.sides = sides

    def roll_die(self):
        """
        Prints a random number between 1 and the number of sides (which has a default value of 6)
        """
        print(random.randint(1, self.sides))

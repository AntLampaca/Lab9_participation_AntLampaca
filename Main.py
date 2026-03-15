"""
Program Name: Main.py
Author: Antoni Labsz
Purpose: Program rolls 3 dices (d6, d10, d20) 10 times each
Starter Code: None
Date: March 15, 2026
"""

#main file gets die class from die.py
from die import Die

# 6-sided die
print("Rolling a 6-sided die 10 times:")
die6 = Die()
for _ in range(10):
    die6.roll_die()

# 10-sided die
print("\nRolling a 10-sided die 10 times:")
die10 = Die(10)
for _ in range(10):
    die10.roll_die()

# 20-sided die
print("\nRolling a 20-sided die 10 times:")
die20 = Die(20)
for _ in range(10):
    die20.roll_die()
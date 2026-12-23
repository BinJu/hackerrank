#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'chiefHopper' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER_ARRAY arr as parameter.
#

"""
The main idea:
Units of height relate directly to units of energy. The bot's energy level is calculated as follows:
    - If the bot's is less than the height of the building, newEnergy = botEnergy - (height - botEnergy)
    - If the bot's is greater than the height of the building, newEnergy = botEnergy + (botEnergy - height)
So the new energy of bot is always newEnergy = botEnergy * 2 - height

As a case below:
    arr = [2, 3, 4, 3, 2]
    botEnergy   height  delta
    4           2       +2
    6           3       +3
    9           4       +5
    14          3       +11
    25          2       +23
    48

We actually wish the the newEnergy at the end to be as less as it could, likely 0.
So if it is zero, what is the previous energy?
previousEnergy * 2 - height = newEnergy

So previousEnergy = (newEnergy + height) / 2
At the end the newEnergy is 0, if we go back along the chain, we should be able to get the initial bot engergy.

Another question bear in my mind is: what if (newEnergy + height) is odd?
To make it, we need the number to be a little bigger to jump to height. For example, if newEnergy is 4 and height is 3, the previous energy should be 4, not 3.
That is why (newEnergy - height + 1) // 2.

Any questions please let me know.
"""
def chiefHopper(arr):
    s = 0
    for a in reversed(arr):
        s = (s + a + 1) // 2
        
    return s

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    result = chiefHopper(arr)

    fptr.write(str(result) + '\n')

    fptr.close()

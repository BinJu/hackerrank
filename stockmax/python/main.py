#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'stockmax' function below.
#
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER_ARRAY prices as parameter.
#

"""
The main idea is to find a point/a fiew points that is higher, and buy before that point as more days as we could.
In real world it is hard to know the price of tomorrow. But here we know all the data. Base on that:
- if a day in future is higher than today, buy it today
- if today is higher than yesterday,we buy at yesterday.
There are a lot of cases to be handled if we go from today to future.
But if we go from the last day of the prices array, things get easy:
- we buy if a previous day is lower than the current day,
- if the current day is lower than previous day, take the previous day as reference.
- cost should be stored for profit calculation
"""
def stockmax(prices):
    LEN = len(prices)
    idx = LEN - 1
    profit = 0
    cost = 0
    anchor = idx # The reference point
    idx -= 1     # Previous day
    while idx >= 0:
        if prices[idx] <= prices[anchor]: # The previous day is lower, buy it and add to cost
            cost += prices[idx]
        else:                             # The previous day is higher, it should be a selling point, calculate the profit, and take the day as reference point
            profit += prices[anchor] * (anchor - idx - 1) - cost
            anchor = idx
            cost = 0
        idx -= 1
    if cost > 0: # The first day price is lower than the reference point, there are still a few profit to be calculated.
        profit += prices[anchor] * (anchor - idx - 1) - cost        
        
    return profit
            
        

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        prices = list(map(int, input().rstrip().split()))

        result = stockmax(prices)

        fptr.write(str(result) + '\n')

    fptr.close()


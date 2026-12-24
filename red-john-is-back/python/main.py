#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'redJohn' function below.
#
# The function is expected to return an INTEGER.
# The function accepts INTEGER n as parameter.
#

"""
This problem contains 2 parts:
- Calculate the possible arrangement M
- Count Primes within the range 1..M (inclusive)

The possible arrangement M needs dp involved to avoid time out.
Here is the idea for dp. When adding a new brick, it can be:
- vertical. This reference the number of i-1
- stacked 4X4. This reference the number of i-4
We go through the length of the wall to get the last dp[n] calculated.

The primes count:
- Initially assume True for each of the numbers, so to mark the non prime number.
- square as upper limit can save time.
- step as p to mark all the following p time number as non prime.
"""
def redJohn(n):
    dp = [1] * (n+1)
    
    for i in range(4, n + 1):
        dp[i] = dp[i-1] + dp[i-4]
    
        
    limit = dp[n]
    if limit < 2:
        return 0

    is_prime = [True] * (limit + 1)   # Assume all the number are prime
    is_prime[0] = is_prime[1] = False # 0 and 1 are non prime 
    p = 2
    while p * p <= limit: # squre root of limit to save time.
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p): # mark all multiples of p as non prime.
                is_prime[multiple] = False
        p += 1

    return sum(is_prime) # sum the primes

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        result = redJohn(n)

        fptr.write(str(result) + '\n')

    fptr.close()


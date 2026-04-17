"""
This is the other code I am analyzing, you can find the original reference here:
I cleared the code a little bit, so that readibility got boost.

https://projecteuler.net/quote_post=443959
"""

import time

with open('./0067_triangle.txt', 'r') as f:
    lines = f.read().splitlines()

Map = []  # Created a list for storing triangle row wise.
for line in lines:
    row = list(map(int, line.split()))
    Map.append(row)

# Up until this point everything is fixed, so I used my method to create the triangle, you can see why after
# looking the original code.

# The reason for me to selecting this code is nearly every code in the internet uses bottom to up technic,
# and it is very boring fixed solution, there are only some little nuances; however, this one uses whole
# another dynamic programming technic.

from functools import lru_cache
# This code contains memoization and instead of doing this technique manually, the writer gets some help from
# predefined functools decorator. Memoization is crucial otherwise, the recursive nature of the function would
# lead enormous running time, which would be very inefficient.

@lru_cache(maxsize=None)
def MPS(coords):
    """
    This function calculates maximum path sum for a given coordinate, it first searches that if any child node
    has already precalculated maximum path sum value, this has been done by the @lru_cache decorator.
    If not it keeps going deeper and deeper to find maximum path sum value for some child node.
    Once it finds it, it gives information in backward flow. So it recursively calculates the maximum path sum
    for the triangle.

    One can think this as a modified version of finding n^th fibonacci number using recursion, with memoization.
    Everything is mostly the same.

    The advantage of this method is not in time efficiency, nor in space efficiency. However, if one knows
    some about recursion theory, without diving into the math and without needing to think complexly, he can
    come up with this solution.
    :param coords:
    :return:
    """
    if coords[0] >= len(Map):  # If we hit the limits, they won't contribute no more
        return 0
    elif coords[0] == len(Map)-1:
        return int(Map[coords[0]][coords[1]])  # The very last rows contributes directly, since there cannot be
                                               # more paths.
    else:
        # Maximum path sum for a given node is either maximum path sum for a left child node or the right one.
        # Depending on which one is bigger.
        return int(Map[coords[0]][coords[1]])+max(MPS((coords[0]+1, coords[1])), MPS((coords[0]+1, coords[1]+1)))

start = time.perf_counter()
print(MPS((0,0)))
end = time.perf_counter()
print("Total time taken:", end-start)
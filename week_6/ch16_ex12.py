"""
generation  ancestor
n   bees(n)
0   1
1   1
2   2
3   3
4   5
5   8
6   13
7   22
------
n   bees(n) = bees(n-1) + bees(n-2)
"""

def bees(n):
    # base case
    if n == 0 or n == 1:
        return 1
    else: # recursive case bees(n) = bees(n-1) + bees(n-2)
        return bees(n-1) + bees(n-2)

import time
start_time = time.time()
bees(20)
end_time = time.time()
time_elapsed = end_time - start_time  # in second
time_per_call = time_elapsed / 2**20
print("time for each call: (s)", time_per_call)

print("time for bees(60): ",
      time_per_call*2**60/60/60/24/365)

bees_n_solution = {}   # store solution {n : bees(n)}
def bees_fast(n):
    # base case
    if n == 0 or n == 1:
        return 1
    else: # recursive case bees(n) = bees(n-1) + bees(n-2)
        # first check the solution, only calculate if the solution is not in there yet
        if n not in bees_n_solution:
            bees_n_solution[n] = bees_fast(n-1) + bees_fast(n-2)
        return bees_n_solution[n]

time_start = time.time()
bees_fast(60)
time_end = time.time()
print("time for solving bees_fast(60): ", time_end - time_start)
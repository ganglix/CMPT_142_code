# n! =  n * (n-1) * (n-2) ... * 1
# n! =  n * (n-1)!  # relationship

def factorial_a(N):
    if N == 0:
        return 1
    else:
        fact_n = factorial_a(N - 1) * N
        return fact_n


# (a) What is the condition for the base case?

# (b) What is the condition for the recursive case?

# (c) What problem is being delegated?

# (d) How is the solution to the delegated problem used?


def factorial_b(N):
    if N > 0:
        return factorial_b(N - 1) * N
    else:
        return 1


# which one is better?
# print('version a', factorial_a(-1)) # error
print('version b', factorial_b(-1)) # wrong answer without alarm, not preferred

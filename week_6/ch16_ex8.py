"""
N   F(N)
0   1
1   2 = F(1) = F(0) + 1
2   4 = F(2) = F(1) + 2
3   7
4   11
5   16

F(N) = F(N-1) + N
"""


def F(n):
    # base case
    if n == 0:
        return 1
    else:
        # recursive case with n-1
        return F(n - 1) + n


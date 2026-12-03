"""
N   F(N)
0   1
1   3 = F(0) + 2
2   5 = F(1) + 2
3   7 = F(2) + 2
4   9
5   11

N-1 F(N-1) = F(N-2) + 2
N   F(N) = F(N-1) + 2
"""

def F(n):
    # base case
    if n == 0:
        return 1
    else:
        # recursive case with n-1

        return F(n-1) + 2




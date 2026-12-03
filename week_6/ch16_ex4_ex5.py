def print_descending(N):
    """ print the number descending to 0, one number per line"""
    if N == 0:
        print(N)
    else:
        # recursive case
        print(N)
        print_descending(N-1)
# print_descending(5)

# (a) What is the condition for the base case?
# (b) What is the condition for the recursive case?
# (c) What problem is being delegated?
# (d) How is the solution to the delegated problem used?
# (e) What does the function do?

def print_ascending(N):
    """ print the number ascending from 0, one number per line"""
    if N == 0:
        print(N)
    else:
        print_ascending(N-1)
        print(N)

print_ascending(5)
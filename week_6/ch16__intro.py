# recursion
# "the family chain of new phones"


# problem solving - delegation metaphor

# 1 find the base case: easiest, simplest form of the problem (easy)
# 2 find a way to reduce the problem: reduce the number of procedures, reduce the number, reduce the length of a list of things (hard)
# 3 find the connection between the reduced problem (recursive case) and the original problem


def is_even(n):
    """
    check if n is even
    n: integer, number to be checked
    returns: boolean, True if n is even, False otherwise
    """
    # base case (easiest version of the problem)
    if n == 0:
        return True
    elif n == 1:
        return False
    else:
        # reduce the problem by n - 2
        # recursive case, delegate the reduced problem to next person
        is_n_minus_2_even = is_even(n-2)

        # whether n is even or not is the same as n-2
        return is_n_minus_2_even

print(is_even(5))

"""
is_even(5)
n = 5
if 5 == 0:
elif 5 == 1:
else:
    is_n_minus_2_even = is_even(5-2)
                        if 3 == 0:
                        elif 3 == 1:
                        else:
                            is_n_minus_2_even = is_even(3-2)
                                                if 1 == 0:
                                                    return True
                                                elif 1 == 1:
                                                    return False                         
                            return False   
    
    return False


print(False)
"""

def is_even_v2(n):
    """
    check if n is even
    n: integer, number to be checked
    returns: boolean, True if n is even, False otherwise
    """
    # base case (easiest version of the problem)
    if n == 0:
        return True
    # elif n == 1:    this base case merged with one recursive case
    #     return False
    else:
        # reduce the problem by n - 1
        # recursive case, delegate the reduced problem to next person
        is_n_minus_1_even = is_even_v2(n-1)

        # whether n is even or not is the opposite as n-1
        return not is_n_minus_1_even

print(is_even_v2(5))

# Write a recursive function to find the smallest value in a list of
# numbers.


# 1 base case
# 2 recursive case (reduced problem, how to reduce)
# 3 relationship between the problem and the reduced problem

def smallest(L):
    """
    returns the smallest number of a list of numbers
    :param L: list, a list of numbers
    :return: int or float, the smallest number in the list L
    """
    # base case
    if len(L) == 1:
        return L[0]
    else:
        # recursive case: reduce the len of the list by taking out the last number L[:-1]
        # find the smallest number in that shortened list
        smallest_short_list = smallest(L[:-1])
        if L[-1] < smallest_short_list:
            return L[-1]
        else:
            return smallest_short_list

def smallest_v1(L):
    """
    returns the smallest number of a list of numbers
    :param L: list, a list of numbers
    :return: int or float, the smallest number in the list L
    """
    # base case
    if len(L) == 0:
        print('empty list')
        return None
    elif len(L) == 1:
        return L[0]
    else:
        # recursive case: reduce the len of the list by half
        # find the smallest number in each half, then return the smaller number
        left_half = L[0: len(L) // 2]
        left_smallest = smallest_v1(left_half)

        right_half = L[len(L) // 2:]
        right_smallest = smallest_v1(right_half)

        if left_smallest < right_smallest:
            return left_smallest
        else:
            return right_smallest

print(smallest_v1([1]))
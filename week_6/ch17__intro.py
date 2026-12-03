# Search algorithm

# search for a number from a list of numbers


# linear search
def linear_membership_search(c, target_key):
    """
    a linear membership search for the target key

    c:          a sequence of numbers or strings
    target_key: the target key for the search
    return: True if target key is in the collection
    """
    # base case
    if len(c) == 0:
        return False
    else:
        # recurse case, reduce the problem by removing the first number, and pass the rest to the next call
        if c[0] == target_key:
            return True
        else:
            return linear_membership_search(c[1:], target_key)














# binary search

def binary_membership_search(c, target_key):
    """
    A binary membership search function
    :param c: list, collection of data, sorted by its search keys
    :param target_key: target key to search for
    :return: True if target key is in the collection
    """
    if len(c) == 0:
        return False
    else:
        middle_idx = (len(c)-1) // 2 # middle number postion round down
        if c[middle_idx] == target_key:
            return True
        else:
            if c[middle_idx] < target_key: # check right half
                return binary_membership_search(c[middle_idx+1:], target_key)
            else: #check left half
                return binary_membership_search(c[:middle_idx], target_key)









# generate an array to work with
import numpy as np
c = np.random.uniform(0,9, size=5).astype(int)
c.sort()
print(f"is 1 in {c}? {binary_membership_search(c, 1)}")


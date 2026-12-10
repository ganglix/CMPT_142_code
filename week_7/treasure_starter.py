def read_data(filename):
    """ reads in data about treasures.
    Each treasure has a name, value, and weight
    
    filename: string. Name of a CSV file where treasures
        are listed 1 per line.
    return: a list of records (dictionaries). Each record
        has the keys "name", "value", and "weight"
    """
    f = open(filename, 'r')
    L = []
    for line in f:
        line = line.rstrip().split(",")
        treasure = {"name": line[0],
                    "value": int(line[1][1:]),
                    "weight": int(line[2]) }
        L.append(treasure)
    return L



def best_value(treasures, capacity):
    """ returns the best value for the given treasures under the given capacity."""
    # base case
    if capacity == 0 or len(treasures) == 0:
        return 0
    else:
        # recursive case, reduction by one procedure
        # we look at the current item, and leave the rest to recursive function calls
        item_undecided = treasures[0]
        if item_undecided["weight"] > capacity:
            # do not take it
            return best_value(treasures[1:], capacity)
        else: # still have capacity for current item, two options
            # option1 take it: remaining best value + current value
            take = best_value(treasures[1:], capacity - item_undecided["weight"]) + item_undecided["value"]

            # option 2, drop it: rmaining best value
            drop = best_value(treasures[1:], capacity)
            return max(take, drop)


file = "room3.txt"
treasures = read_data(file)
print('best value:', best_value(treasures, 300))

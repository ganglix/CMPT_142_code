# Topic(s): Reading Files
# read file and create a list of dictionaries to store data
# looks like this:
# scientists = [{"name": "Isaac Newton",
#                "birth_year": 1643,
#                "death_year": 1727},
#               {"name": "Albert Einstein",
#                "birth_year": 1879,
#                "death_year": 1955}]

# path
file_path = './subfolder/scientists_data.txt'  # . means current folder: week_5

# open, read, parse, store
f = open(file_path, 'r')

scientists = []

for line in f:
    line = line.rstrip().split(',')
    # create a dict for each line (scientist)
    sci_dict = {'name': line[0],
                'birth_year': int(line[1]),
                'death_year': int(line[2]),
                'die_at_age': int(line[2])- int(line[1])}
    # append it to the list
    scientists.append(sci_dict)

from pprint import pprint  # pretty print
pprint(scientists)

# close the file
f.close()


# Read in the file data to create dictionary extensions that
# maps extension numbers to employees

# workflow
# 0 for this task, initialize a dict
extension = {}

# 1 find the directory and file name

# absolute path
# file_path = r'C:\Users\gal894\PycharmProjects\CMPT_142_code\week_5\ext_directory_data.txt'
# note: for windows system add r at the front to mark it as raw string, so the \ works

# relative path
# . means current folder: is the folder containing this file
# .. means parent folder: is the (high level) folder containing the folder that contains the current file

# file_path = './ext_directory_data.txt'  # . means week_5 folder
# file_path = '../week_5/ext_directory_data.txt' # .. means CMPT_142_code

# by default, python will look for your file in the current folder
file_path = 'ext_directory_data.txt'

# 2 open the file
f = open(file_path, 'r') # r: read mode

# 3 read the first line, and then read the second line... line by line
    # add ext number and name to the dict
for line in f:
    line = line.rstrip()  # remove the tailing invisible newline'\n'
    # parse the line to the information we need
    line = line.split(',')  # .split() converts a long string into a list of substrings
    ext_number = int(line[0])
    name = line[1]
    extension[ext_number] = name

print(extension)

# 4 close the file
f.close()


print(sum([]))

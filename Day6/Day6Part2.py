import re
import math

overall_input = []
matrix = []

with open('input_full.txt') as f:
    for line in f:
        line = line.replace('\n', '')
        overall_input.append(line)

# Get each operator (+ or *) along with accompanying whitespace
operators_list = re.findall(r'(\*\s*|\+\s*)', overall_input[-1:][0])

# Split each input row into items surrounded by the appropriate amount of whitespace
for row in overall_input[:-1]:
    temp_list = []
    start_position = 0
    end_position = 0
    for i, item in enumerate(operators_list):
        end_position += len(item)
        if i < (len(operators_list) - 1):
            temp_list.append(row[start_position:end_position])
        else:
            temp_list.append(row[start_position:])
        start_position += len(item)
    matrix.append(temp_list)
matrix.append(operators_list)

res = [list(row) for row in zip(*matrix)]

# have to handle edge case of last items not containing any trailing spaces
# get length of largest item
l = len(max(res[-1:][0], key=len))
# pad all items to len length
for i, item in enumerate(res[-1:][0]):
    res[-1:][0][i] = item.ljust(l)

# transpose again
new_matrix = []
for problem in res:
    temp_list = []
    for item in problem:
        temp_list.append(list(item))
    res = [list(row) for row in zip(*temp_list)]
    new_matrix.append(res)

grand_total = 0
for new_problem in new_matrix:
    temp_list = []
    # strip out the operands
    operand = new_problem[0][-1:][0]
    new_problem[0].remove(operand)
    # turn each sublist into an integer
    for number in new_problem:
        number = ''.join(number).strip()
        if number != '':
            temp_list.append(int(number))
    # now do the operation
    if operand == '*':
        solution = math.prod(temp_list)
    elif operand == '+':
        solution = sum(temp_list)
    else: solution = 0
    grand_total += solution
print(grand_total)

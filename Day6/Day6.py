import re
import math

overall_input = []
matrix = []

with open('input_full.txt') as f:
    for line in f:
        line = line.rstrip('\n')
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
# print(matrix)

res = [list(row) for row in zip(*matrix)]
# print(res)

grand_total = 0
for problem in res:
    int_list = []
    # get the operator
    operator = problem[-1:][0].strip()
    # get the numbers as integers
    int_list = [int(item) for item in problem[:-1]]
    if operator == '*':
        solution = math.prod(int_list)
    elif operator == '+':
        solution = sum(int_list)
    else: solution = 0
    grand_total += solution
print(grand_total)
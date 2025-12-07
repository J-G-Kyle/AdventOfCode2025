# load database into memory
ranges_list = []
with open('database_full.txt') as database_file:
    for line in database_file:
        range_string = line.rstrip()
        range_tuple = (int(range_string.split('-')[0]), int(range_string.split('-')[1]))
        ranges_list.append(range_tuple)

def check_if_input_is_in_a_range(input, ranges_list):
    for range_tuple in ranges_list:
        if range_tuple[0] <= input <= range_tuple[1]:
            return 1

with open('input_full.txt') as f:
    inputs = []
    total_fresh = 0
    for line in f:
        input = int(line.rstrip())
        if check_if_input_is_in_a_range(input, ranges_list):
            total_fresh += 1
    print(total_fresh)
def can_input_be_split_in_two(number):
    if len(number)%2 == 0:
        return True
    else: return False

with open('input_full.txt') as f:
    ranges = []
    total = 0
    for line in f:
        input = line.rstrip()

        inputs = input.split(',')

        for range_string in inputs:
            range_tuple = (int(range_string.split('-')[0]), int(range_string.split('-')[1]))
            ranges.append(range_tuple)

        for range_tuple in ranges:
            for i in range(range_tuple[0], range_tuple[1]):
                i = str(i)
                to_be_checked = can_input_be_split_in_two(i)
                if to_be_checked == True:
                    slice = int(len(i)/2)
                    first_half = i[0:slice]
                    second_half = i[-slice:]
                    if first_half == second_half:
                        print(i)
                        total += int(i)
                #print(f"{i=}, {to_be_checked=}")
    print(total)

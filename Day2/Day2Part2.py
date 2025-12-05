import textwrap

def get_all_valid_splits(number):
    all_splits = []
    max_split = len(number)
    for i in range(1, max_split):
        if len(number)%i == 0:
            all_splits.append(i)
    return all_splits


with open('input_full.txt') as f:
    ranges = []
    number_parts = []
    total = 0
    for line in f:
        input = line.rstrip()
        inputs = input.split(',')

        for range_string in inputs:
            range_tuple = (int(range_string.split('-')[0]), int(range_string.split('-')[1]))
            ranges.append(range_tuple)

        for range_tuple in ranges:
            for i in range(range_tuple[0], range_tuple[1]+1):
                i = str(i)
                splits = get_all_valid_splits(i)

                for split in splits:
                    number_parts = textwrap.wrap(i, split)
                    number_set = set(number_parts)

                    if len(number_set) == 1:
                        # found the repeats
                        #print(f"{i=}, {number_set=}")
                        total += int(i)
                        break

    print(total)

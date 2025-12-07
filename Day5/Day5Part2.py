def create_combined_range(range1, range2):
    combined_range = (range1[0], range2[1])
    return combined_range


def recursive_range_combination(ranges_sorted):
    keep_checking_for_overlaps = False
    result =[(a,b) for a,b in zip(ranges_sorted,ranges_sorted[1:])]
    for range_tuple in result:
        # range_tuple e.g. ((3, 5), (10, 14))
        x_start = range_tuple[0][0]
        x_end = range_tuple[0][1]
        y_start = range_tuple[1][0]
        y_end = range_tuple[1][1]
        if x_start <= y_end and y_start <= x_end:
            # There is an overlap
            keep_checking_for_overlaps = True
            # print(range_tuple)
            combined_range = (min(range_tuple[0][0],range_tuple[1][0]), max(range_tuple[0][1], range_tuple[1][1]))
            # print(f"{combined_range=}")
            # remove the original ranges
            if range_tuple[0] in ranges_sorted:
                ranges_sorted.remove(range_tuple[0])
            if range_tuple[1] in ranges_sorted:
                ranges_sorted.remove(range_tuple[1])
            # Add in the combined range
            ranges_sorted.append(combined_range)

        # need to handle cases where x_end > y_end
        # (2,11) (3,5)
        elif x_start <= y_end and y_end <= x_end:
            keep_checking_for_overlaps = True
            combined_range = (min(range_tuple[0][0],range_tuple[1][0]), max(range_tuple[0][1], range_tuple[1][1]))
            if range_tuple[0] in ranges_sorted:
                ranges_sorted.remove(range_tuple[0])
            if range_tuple[1] in ranges_sorted:
                ranges_sorted.remove(range_tuple[1])
            # Add in the combined range
            ranges_sorted.append(combined_range)

    # re-sort the list
    ranges_sorted = sorted(ranges_sorted, key=lambda item: item[0])
    if keep_checking_for_overlaps:
        return recursive_range_combination(ranges_sorted)
    else: return ranges_sorted


# load database into memory
ranges = []
with open('database_full.txt') as database_file:
    for line in database_file:
        range_string = line.rstrip()
        range_tuple = (int(range_string.split('-')[0]), int(range_string.split('-')[1]))
        ranges.append(range_tuple)
        ranges_sorted_original = sorted(ranges, key=lambda item: item[0])
print(f"{ranges_sorted_original=}")
all_overlaps_removed = recursive_range_combination(ranges_sorted_original)
print(f"{all_overlaps_removed=}")

# count how many items now in the list
total_items = 0
for item in all_overlaps_removed:
    total_items += (item[1] - item[0] + 1)

print(total_items)

# 314103091388626 is too low
# 363020230375199 is too high
# 338189277144473

def check_around_roll(array, roll_position, row_number):
    positions_to_check = []
    total_adjacent_rolls = 0
    if roll_position > 0:
        positions_to_check.append((roll_position-1))
    if roll_position < (len(array[0]) - 1):
        positions_to_check.append(roll_position+1)
    # 2 beside roll - check these first so I don't include the roll itself
    for pos in positions_to_check:
        current_row = array[row_number]
        if current_row[pos] == '@':
            total_adjacent_rolls += 1

    # 3 above roll
    if row_number > 0: # don't go out of bounds at top
        above_row = array[(row_number - 1)]
        positions_to_check.append(roll_position)
        for pos in positions_to_check:
            if above_row[pos] == '@':
                total_adjacent_rolls += 1
    # 3 below roll
    if row_number < (len(array) - 1): # don't go out of bounds at bottom
        below_row = array[(row_number + 1)]
        if roll_position not in positions_to_check:
            positions_to_check.append(roll_position)
        for pos in positions_to_check:
            if below_row[pos] == '@':
                total_adjacent_rolls += 1
    return total_adjacent_rolls

def remove_rolls_recursive(array, total_rolls_removed):
    total_accessible_rolls = 0 # start fresh each time I call this
    # loop through each row in the array dictionary
    for i in range(0, (len(array))):
        line_to_check = array[i]
        positions_of_removable_rolls = []

        # get position of each roll in a line
        gen = (i for i, x in enumerate(line_to_check) if x == '@')
        for roll_position in gen:
            total_adjacent_rolls = check_around_roll(array, roll_position, i)
            if total_adjacent_rolls < 4:
                total_accessible_rolls += 1
                total_rolls_removed += 1
                # roll can be removed
                positions_of_removable_rolls.append(roll_position)
                # print(f"Roll accessible: row{i}, {roll_position=}")
        list_item_of_row = list(array[i])
        for pos in positions_of_removable_rolls:
            list_item_of_row[pos] = 'x'
        updated_array[i] = "".join(list_item_of_row)

    if total_accessible_rolls == 0:
        return total_rolls_removed
    else: return remove_rolls_recursive(updated_array, total_rolls_removed)

with open('input_full.txt') as f:
    array = {}
    updated_array = {}
    total_accessible_rolls = 0
    row_counter = 0
    for line in f:
        input = line.rstrip()
        array[row_counter] = input
        row_counter += 1

    total_rolls_removed = remove_rolls_recursive(array, total_accessible_rolls)
    print(total_rolls_removed)

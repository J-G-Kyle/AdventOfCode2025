
def recursive_digit_find(bank_list, start_position, slice_position, output, now_ignored_list, pos):
    if slice_position == 0:
        return output
    else:
        if slice_position == 1:
            bank_list_to_check = bank_list[start_position:]
        else:
            bank_list_to_check = bank_list[start_position:-slice_position+1]
        res = max(bank_list_to_check)
        pos += (bank_list_to_check.index(res) + 1)
        output += res
        slice_position -= 1
        now_ignored_list = bank_list[:-len(bank_list)+pos]
        return recursive_digit_find(bank_list, len(now_ignored_list), slice_position, output, now_ignored_list, pos)



with open('input_full.txt') as f:
    bank = []
    total_joltage = 0
    for line in f:
        input = line.rstrip()

        max_joltage = recursive_digit_find(input, 0,12, '', [], 0)

        print(max_joltage)

        total_joltage += int(max_joltage)
        # print(input)

    print(total_joltage)
def find_largest_digit(bank_list):
    # given full bank_list, find the largest digit and position ignoring the end number?
    res = max(bank_list[:-1])
    return res, bank_list.index(res)


def find_second_digit(bank_list, first_digit_position):
    # given full list, find largest digit of remaining list
    res = max(bank_list[first_digit_position+1:])

    return res


with open('input_full.txt') as f:
    bank = []
    total_joltage = 0
    for line in f:
        input = line.rstrip()
        largest_digit, largest_position = find_largest_digit(input)
        second_digit = find_second_digit(input, largest_position)

        maximum_bank_joltage = largest_digit + second_digit
        total_joltage += int(maximum_bank_joltage)
        # print(input)
        # print((largest_digit, second_digit))
    print(total_joltage)

def turn_dial(direction, dial, value):
    if value > 100:
        value = int(str(value)[-2:])

    if direction == "L":
        dial = dial - value
    elif direction == "R":
        dial = dial + value

    if dial < 0:
        dial += 100
    elif dial > 99:
        dial -= 100

    return dial

with open('input_full.txt') as f:
    dial = 50
    password = 0
    for line in f:
        dial = turn_dial(line[0], dial, int(line[1:]))
        if dial == 0:
            password += 1

    print(password)

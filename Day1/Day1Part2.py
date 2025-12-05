from os import pwrite


def turn_dial(direction, dial, value):
    if value > 100:
        value = int(str(value)[-2:])

    if direction == "L":
        dial = dial - value
    elif direction == "R":
        dial = dial + value

    if dial < 0:
        dial += 100
    elif dial >= 100:
        dial -= 100
    return dial

def passed_zero(direction, dial, value):
    # check how many times it passed 0 when value over 100
    addtopassword = 0
    newvalue = value
    if value > 100:
        newvalue = int(str(value)[-2:])
        addtopassword = int(str(value)[0:-2])

    if direction == 'R':
        if (dial + newvalue) > 100:
            addtopassword += 1

    if direction == 'L':
        if (dial - newvalue) < 0 and dial != 0:
            addtopassword += 1

    return addtopassword

with open('input_full.txt') as f:
    dial = 50
    password = 0
    for line in f:
        addtopassword = passed_zero(line[0], dial, int(line[1:]))

        dial = turn_dial(line[0], dial, int(line[1:]))
        if dial == 0:
            password += 1
        password += addtopassword
        #print(f"{dial=}, {addtopassword=}, {password=}")
    print(password)
    print(dial)

import re
from collections import deque

def calculate(number, button):
    if button.startswith('/'):
        operator_number = int(button[1:])
        if number != '':
            number //= operator_number

    elif button.startswith('*'):
        operator_number = int(button[1:])
        if number != '':
            number *= operator_number

    elif '->' in button:
        operator_number_1, operator_number_2 = button.split('->')
        if number != '':
            number = int(str(number).replace(operator_number_1, operator_number_2))

    elif button == 'bksp':
        number = str(number)[:-1]
        number = int(number) if number else ''

    elif button == 'oct':
        if number != '':
            number = int(oct(number)[2:])

    else:
        number = int(str(number) + button)

    return number


buttons = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"
buttons = [b for b in re.split(r'[\[\]\s]+', buttons) if b]

queue = deque([0])
visited = {0}

while len(queue) > 0:
    number = queue.pop()

    for b in buttons:
        new_number = calculate(number, b)

        if len(str(new_number)) > 4:
            continue

        if new_number in visited:
            continue

        if new_number != '':
            queue.append(new_number)
            visited.add(new_number)

print(sum(visited))
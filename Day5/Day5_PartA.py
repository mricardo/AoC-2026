import re
from itertools import product


def calculate(elements):
    number = 0

    for e in elements:
        if e.startswith('/'):
            operator_number = int(e[1:])
            if number != '':
                number //= operator_number

        elif e.startswith('*'):
            operator_number = int(e[1:])
            if number != '':
                number *= operator_number

        elif '->' in e:
            operator_number_1, operator_number_2 = e.split('->')
            if number != '':
                number = int(str(number).replace(operator_number_1, operator_number_2))

        elif e == 'bksp':
            number = str(number)[:-1]
            number = int(number) if number else ''

        elif e == 'oct':
            if number != '':
                number = int(oct(number)[2:])

        else:
            number = int(str(number) + e)

    return number


buttons = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"
buttons = [b for b in re.split(r'[\[\]\s]+', buttons) if b]

results = set()

for n in range(1, 4):
    for p in product(buttons, repeat=n):
        result = calculate(p)
        if result != '':
            results.add(result)

print(sum(results))

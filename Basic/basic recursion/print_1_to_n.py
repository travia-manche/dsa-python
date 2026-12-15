"""
Print Numbers from 1 to N
N = 5
Output: 1 2 3 4 5
"""


def print_1_to_n(start, number):
    if start > number:
        return
    print(start)
    print_1_to_n(start + 1, number)


print_1_to_n(1, 5)


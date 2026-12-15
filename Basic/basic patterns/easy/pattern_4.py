"""
Print following pattern:-
size = 5

1
22
333
4444
55555
"""


def print_pattern(size):
    for i in range(1, size + 1):
        for j in range(1, i+1):
            print(f'{i}', end="")
        print()


print_pattern(5)


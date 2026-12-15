"""
Print following pattern:-
size = 5

1
12
123
1234
12345
"""


def print_pattern(size):
    for i in range(1, size + 1):
        for j in range(1, i+1):
            print(f'{j}', end="")
        print()


print_pattern(5)

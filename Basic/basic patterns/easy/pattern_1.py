"""
Print following pattern:-
size = 5

*****
*****
*****
*****
*****

"""


def print_pattern(size):
    for i in range(1, size + 1):
        for j in range(1, size + 1):
            print(f'*', end="")
        print()


print_pattern(5)

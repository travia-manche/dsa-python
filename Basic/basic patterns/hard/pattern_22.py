"""
Print following pattern:-
size = 4
Print a square of size 4
4 4 4 4 4 4 4
4 3 3 3 3 3 4
4 3 2 2 2 3 4
4 3 2 1 2 3 4
4 3 2 2 2 3 4
4 3 3 3 3 3 4
4 4 4 4 4 4 4
"""


def print_pattern(size):
    for i in range(0, (size*2)-1):
        for j in range(0, (size*2)-1):
            val = size-min(i, j, ((size*2-2)-i), ((size*2-2)-j))
            print(val, end="")
        print()


print_pattern(4)

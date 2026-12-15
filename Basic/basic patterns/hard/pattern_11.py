"""
Print following pattern:-
size = 5

1
0 1
1 0 1
0 1 0 1
1 0 1 0 1

"""


def print_pattern(size):
    for i in range(size+1):
        if i % 2 == 0:
            start = 1
        else:
            start = 0

        for j in range(i):
            start = 1 - start
            print(start, end="")
        print()


print_pattern(5)


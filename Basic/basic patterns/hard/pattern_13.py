"""
Print following pattern:-
size = 5

1
2 3
3 4 5
6 7 8 9 10
11 12 13 14 15
"""


def print_pattern(size):
    increment = 0
    for i in range(1, size+1):
        for j in range(1, i+1):
            print(f"{increment + 1}", end=" ")
            increment += 1
        print()


print_pattern(5)


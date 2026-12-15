"""
Print following pattern:-
size = 5
Print a square of size 5
* * * * *
*       *
*       *
* * * * *

"""


def print_pattern(size):
    for i in range(0, size):
        for j in range(0, size):
            if i == 0 or i == size - 1:
                print("*", end=" ")
            elif j == 0 or j == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()



print_pattern(5)

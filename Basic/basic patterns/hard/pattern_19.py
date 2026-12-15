"""
Print following pattern:-
size = 5
**********
****  ****
***    ***
**      **
*        *
*        *
**      **
***    ***
****  ****
**********
"""


def print_pattern(size):
    for i in range(0, size):
        for j in range(0, size-i):
            print("*", end="")
        for j in range(0, i*2):
            print(" ", end="")
        for j in range(0, size-i):
            print("*", end="")
        print()

    for i in range(0, size):
        for j in range(0, i+1):
            print("*", end="")
        for j in range(0, (size-1-i)*2):
            print(" ", end="")
        for j in range(0, i+1):
            print("*", end="")

        print()


print_pattern(5)

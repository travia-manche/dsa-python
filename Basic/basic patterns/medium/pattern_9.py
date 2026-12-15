"""
Print following pattern:-
    *
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *

"""


def print_pattern(size):
    for i in range(size):
        for j in range(size - i, 1, -1):
            print(" ", end="")
        for j in range(0, (2*i) + 1):
            print("*", end="")
        print()
    k = size
    while size > 0:
        for j in range(0, k-size):
            print(" ", end="")
        for j in range(0, (2*size) - 1):
            print("*", end="")
        size -= 1
        print()


print_pattern(5)


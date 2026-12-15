"""
Print following pattern:-
size = 5

*********
 *******
  *****
   ***
    *
Hint: print(size - index to size + index)
"""


def print_pattern(size):
    i = size
    while size > 0:
        for j in range(0, i-size):
            print(" ", end="")
        for j in range(0, (2*size) - 1):
            print("*", end="")
        size -= 1
        print()


print_pattern(5)


"""
Print following pattern:-
size = 5

    *
   ***
  *****
 *******
*********

for i in range(r):
    sp = r - i - 1
    star = 2 * i + 1
    print(" " * sp + "*" * star)
Hint: print(size - index to size + index)
"""


def print_pattern(size):
    for i in range(size):
        for j in range(size - i, 1, -1):
            print(" ", end="")
        for j in range(0, (2*i) + 1):
            print("*", end="")
        print()


print_pattern(5)


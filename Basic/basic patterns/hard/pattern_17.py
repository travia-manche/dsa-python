"""
Print following pattern:-
size = 5

    A
   ABA
  ABCBA
 ABCDCBA
ABCDEDECBA
"""


def print_pattern(size):
    for i in range(0, size):
        for j in range(0, size-i):
            print(chr(ord('A')+j), end='')
        for j in range(0, i+1):
            print(chr(ord("A")+i), end="")
        print()


print_pattern(5)


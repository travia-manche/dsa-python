"""
Print following pattern:-
size = 5

A
AB
ABC
ABCD
ABCDE
"""


def print_pattern(size):
    for i in range(size+1):
        for j in range(ord("A"), ord("A")+i):
            print(chr(j), end="")
        print()


print_pattern(5)


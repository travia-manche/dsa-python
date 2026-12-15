"""
Print following pattern:-
size = 5

ABCDE
ABCD
ABC
AB
A
"""


def print_pattern(size):
    for i in range(size+1):
        loop_size = size - i
        for j in range(ord("A"), ord("A") + loop_size):
            print(chr(j), end="")
        print()


print_pattern(5)


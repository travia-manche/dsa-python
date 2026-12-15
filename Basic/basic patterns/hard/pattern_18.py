"""
Print following pattern:-
size = 5

E
D E
C D E
B C D E
A B C D E

"""


def print_pattern(size):
    for i in range(size, 0, -1):
        for j in range(i, size+1):
            print(chr(ord('A')+j-1), end='')
        print()


print_pattern(5)


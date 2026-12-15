"""
Print following pattern:-
size = 5

12345
1234
123
12
1
"""


def print_pattern(size):
    while size >= 1:
        for j in range(1, size + 1):
            print(j, end="")
        print()
        size -= 1


print_pattern(5)


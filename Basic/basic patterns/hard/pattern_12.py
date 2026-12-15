"""
Print following pattern:-
size = 5

1       1
12     21
123   321
1234 4321
123454321
"""


def print_pattern(size):
    for i in range(1, size+1):
        for j in range(1, i+1):
            print(j, end="")
        for j in range(1, ((size*2)-(2*i))+1):
            print(" ", end="")
        for j in range(1, i+1):
            print(j, end="")
        print()


print_pattern(5)


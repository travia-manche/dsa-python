"""
Print Numbers from N to 1
N = 5
Output: 5 4 3 2 1
"""


def print_name_n_times(N):
    if N < 1:
        return
    print(N)
    print_name_n_times(N - 1)


print(print_name_n_times(5))

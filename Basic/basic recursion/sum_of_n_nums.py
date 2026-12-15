"""
Sum of N numbers
N = 5
5 + 4 + 3 + 2 + 1
Output: 15
"""


def sum_of_n_nums(N):
    if N == 1:
        return 1
    sum1 = N + sum_of_n_nums(N - 1)
    return sum1


print(sum_of_n_nums(5))


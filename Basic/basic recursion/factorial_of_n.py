"""
Factorial of N numbers
N = 5
5 * 4 * 3 * 2 * 1
Output: 15
"""


def factorial_of_n_nums(N):
    if N == 1:
        return 1
    fact1 = N * factorial_of_n_nums(N - 1)
    return fact1


print(factorial_of_n_nums(5))


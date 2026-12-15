"""
Fibonacci numbers till N
N = 7
Output: [0, 1, 1, 2, 3, 5, 8, 13]
"""


def fibonacci_nums(N):
    if N == 1:
        return 0
    elif N == 2:
        return 1

    return fibonacci_nums(N-1) + fibonacci_nums(N-2)


def print_fibonacci_number(N):
    fibo_list = list()
    for i in range(1, N+1):
        fibo_list.append(fibonacci_nums(i))

    return fibo_list


print(print_fibonacci_number(8))

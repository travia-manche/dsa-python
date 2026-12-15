"""
Check if the number is prime or not.
If num = 36, then it's not Prime Number.
If num = 53, then it's a Prime Number.
"""


import math


def is_prime(num):
    prime_flag = True
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            prime_flag = False
            break

    if prime_flag:
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")

    return


print(is_prime(53))

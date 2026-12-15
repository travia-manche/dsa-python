"""
Print All Divisors of a given number
If num = 36, then we will need to print all the possible numbers which divides 36 with any reminder.
Output: 1, 2, 3, 4, 6, 9, 12, 18, 36
"""
import math


# Brute Force

def print_all_divisors(num):
    divisors = list()
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)

    print(divisors)
    return True


print(print_all_divisors(36))


# Optimum Solution


def print_all_divisors(num):
    divisors = list()
    for i in range(1, int(math.sqrt(num)) + 1):
        if num % i == 0:
            divisors.append(i)
            if i != num // i:
                divisors.append(num // i)

    print(divisors)
    return True


print(print_all_divisors(36))
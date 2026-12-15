"""
Count all digits of a number
num=12345
"""

import math
# Brute Force Method


def count_digits(num):
    count = 0
    while num > 0:
        num = num // 10
        count += 1
    return count


print(count_digits(12345))


# Optimal Method


def count_digits(num):
    count = int(math.log(num, 10) + 1)
    return count


print(count_digits(12345))

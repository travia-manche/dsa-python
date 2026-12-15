"""
Reverse a number
num=12345
"""


def reverse(num):
    reversed_num = 0
    while num > 0:
        digit = num % 10
        num = num // 10
        reversed_num = 10*reversed_num + digit
    return reversed_num


print(reverse(12345))
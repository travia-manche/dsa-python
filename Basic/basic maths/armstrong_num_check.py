"""
Check if a number is an Armstrong number
Ex:-
num1 = 153. So its size is 3
# sum = (1 ** size) + (5 ** size) + (3 ** size)
# If sum == num1, then it's an armstrong number.
"""

import math


def is_armstrong(num):
    arm_sum = 0
    original_num = num
    size = int(math.log(num, 10) + 1)
    while num > 0:
        digit = num % 10
        arm_sum += (digit ** size)
        num //= 10
    if original_num == arm_sum:
        print(f"{original_num} is an armstrong number")
        return True
    else:
        print(f"{original_num} is not an armstrong number")
        return False


print(is_armstrong(371))

"""
Find GCD or HCF of two numbers
num1 = 5, num2 = 10
"""


# Normal Approach

def find_gcd(num1, num2):
    if num2 > num1:
        num1, num2 = num2, num1

    while num2 > 1:
        if num1 % num2 == 0:
            return num2
        else:
            num2 -= 1

    return 1


print(find_gcd(15, 25))


# Euclidean Algorithm


def find_gcd(num1, num2):
    if num1 > num2:
        num1, num2 = num2, num1

    rem = 1
    while rem > 0:
        rem = num1 % num2
        if rem == 0:
            return num2
        num1, num2 = num2, rem

    return 1


print(find_gcd(15, 25))


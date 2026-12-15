"""
Check a number is palindrome
num=12321
"""


def check_palindrome(num):
    original_num = num
    reversed_num = 0
    while num>0:
        digit = num % 10
        num = num // 10
        reversed_num = reversed_num * 10 + digit

    if original_num == reversed_num:
        return "Palindrome"
    else:
        return "Not Palindrome"


print(check_palindrome(123454321))

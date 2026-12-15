"""
Check a string is a palindrome or not.
input = aabaa
output = Palindrome

input = aaba
output = Not Palindrome
"""


# 2 pointers


def check_palidrome_2_pointers(str1):
    first_pointer = 0
    last_pointer = len(str1) - 1
    flag = True

    while first_pointer < last_pointer:
        if str1[first_pointer] != str1[last_pointer]:
            flag = False
            break

        first_pointer += 1
        last_pointer -= 1

    if flag:
        return "Palindrome"
    else:
        return "Not Palindrome"


print(check_palidrome_2_pointers("aabaa"))
print(check_palidrome_2_pointers("aaba"))

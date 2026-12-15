"""
Reverse a list using 2 pointers
input = [1,2,3,4,5]
output = [5,4,3,2,1]
"""


def reverse_list(list1):
    first_pointer = 0
    last_pointer = len(list1) - 1

    while first_pointer < last_pointer:
        list1[last_pointer], list1[first_pointer] = list1[first_pointer], list1[last_pointer]
        first_pointer = first_pointer + 1
        last_pointer = last_pointer - 1

    return list1


print(reverse_list([1, 2, 3, 4, 5]))

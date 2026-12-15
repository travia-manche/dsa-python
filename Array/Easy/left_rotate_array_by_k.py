"""
Given a list, do a left rotation by kth element.
Input:-
List : [6,2,8,3,7,9,1,4,5]
K = 1
side = left
Output: [2,8,3,7,9,1,4,5,6]

List : [6,2,8,3,7,9,1,4,5]
K = 3
side = right
Output: [1,4,5,6,2,8,3,7,9]

Time Complexity: O(n)
Space Complexity: O(1)
"""


def reverse_list(lst, start, end):

    while start < end:
        lst[start], lst[end] = lst[end], lst[start]
        start += 1
        end -= 1


def kth_rotate(lst, k, side):

    if side == 'left':
        reverse_list(lst, 0, k - 1)
        reverse_list(lst, k, len(lst)-1)
        reverse_list(lst, 0, len(lst)-1)
    elif side == 'right':
        # Reverse the array
        reverse_list(lst, 0, len(lst) - 1)
        reverse_list(lst, 0, k-1)
        reverse_list(lst, k, len(lst) - 1)

    return lst


print(kth_rotate([6, 2, 8, 3, 7, 9, 1, 4, 5], 3, 'left'))

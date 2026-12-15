"""
Given a list, do a left rotation by one element.
Input:-
List : [6,2,8,3,7,9,1,4,5]
Output: [2,8,3,7,9,1,4,5,6]

Time Complexity: O(n)
Space Complexity: O(1)
"""


def left_rotate(lst):
    first_element = lst[0]
    for i in range(0, len(lst)-1):
        lst[i-1] = lst[i]

    lst[-1] = first_element
    return lst


print(left_rotate([6,2,8,3,7,9,1,4,5]))

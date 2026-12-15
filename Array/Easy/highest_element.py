"""
Given a list of elements, find the highest element in the list.
Input:-
List : [6,2,8,3,7,9,1,4,5]
Output: 9

Time Complexity: O(n)
Space Complexity: O(1)
"""


def highest_element(lst):
    max_value = lst[0]
    for element in lst:
        if element > max_value:
            max_value = element

    return max_value


print(highest_element([6, 2, 8, 3, 7, 9, 1, 4, 5]))

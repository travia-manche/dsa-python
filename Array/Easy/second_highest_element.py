"""
Given a list of elements, find the highest element in the list.
Input:-
List : [6,2,8,3,7,9,1,4,5]
Output: 8

Time Complexity: O(n)
Space Complexity: O(1)
"""


def second_highest_element(lst):
    if len(set(lst)) == 1:
        return "No 2nd highest element"
    max_value = float("-inf")
    sec_max_value = float("-inf")
    for element in lst:
        if element > max_value:
            sec_max_value = max_value
            max_value = element
        elif element > sec_max_value:
            sec_max_value = element

    return sec_max_value


print(second_highest_element([6, 2]))

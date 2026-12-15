"""
Check the given list is sorted or not.
Input:-
List : [6,2,8,3,7,9,1,4,5]
Output: Not Sorted

List: [1,2,3,4,5,6,7,8,9]
Output: Sorted

Time Complexity: O(n)
Space Complexity: O(1)
"""


def check_sorted_array(lst):
    if len(lst) < 2:
        return "Sorted"

    i = 1
    flag = False
    while i < len(lst):
        if lst[i] > lst[i-1]:
            flag = True
            i += 1
        else:
            flag = False
            break

    if flag:
        return "Sorted"
    else:
        return "Not Sorted"


print(check_sorted_array([6, 2, 8, 13, 7, 19, 1, 4, 5, 18]))
print(check_sorted_array([1, 2, 3, 4, 5, 6, 7, 8, 9]))

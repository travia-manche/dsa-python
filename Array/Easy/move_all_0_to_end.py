"""
Move all 0 in a list to the end.
Input: [1,0,2,3,0,5,7,0,9,0]
Output: [1,2,3,5,7,9,0,0,0]

Time Complexity: O(n)
Space Complexity: O(1)
"""


def swap_fun(lst):
    j = -1
    for i in range(len(lst)):
        if lst[i] == 0:
            j = i
            break

    if j == -1:
        return lst

    for i in range(j+1, len(lst)):
        print(j)
        if lst[i] != 0:
            lst[i], lst[j] = lst[j], lst[i]
            j += 1

    return lst


print(swap_fun([1, 0, 2, 3, 0, 5, 7, 0, 9, 0]))
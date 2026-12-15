"""
Given an array of size n, find element whose occurance is more than n/2
Example: [7, 0, 0, 1, 7, 7, 2, 7, 7]
Output: 7

Time Complexity: O(n)
Space Complexity: O(1)
"""


# Better Approach


def find_majority_element(arr):
    dict_arr = {}
    for i in arr:
        if i not in dict_arr:
            dict_arr[i] = 1
        else:
            dict_arr[i] = dict_arr[i] + 1
            if dict_arr[i] >= len(arr)//2:
                return i

    return -1


print(find_majority_element([7, 0, 0, 1, 7, 7, 2, 7, 7]))


# Optimal Approach (Moore's Voting Algo)


def find_majority_element(arr):
    element = arr[0]
    count = 0
    i = 0
    frq = 0
    while i < len(arr)-1:
        if element == arr[i]:
            count += 1
        else:
            count -= 1
        i += 1
        if count == 0:
            element = arr[i]

    for i in arr:
        if element == arr[i]:
            frq += 1

    if frq >= len(arr)//2:
        return element
    else:
        return -1


print(find_majority_element([7, 0, 0, 1, 7, 7, 2, 7, 7]))
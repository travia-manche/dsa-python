"""
Given an array of element 0s, 1s and 2s, sort the array.
Example: [2, 1, 2, 2, 0, 0, 0, 0, 1, 1, 1]
Output: [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2]

Time Complexity: O(n)
Space Complexity: O(1)
"""


# Optimal Approach (Dutch National Flag Algo)


def sort_array(arr):
    low = 0
    mid = 0
    high = len(arr)-1

    while mid <= high:
        if arr[mid] == 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            low += 1
            mid += 1
        elif arr[mid] == 1:
            mid += 1
        elif arr[mid] == 2:
            arr[mid], arr[high] = arr[high], arr[mid]
            high -= 1

    return arr


print(sort_array([2, 1, 2, 2, 0, 0, 0, 0, 1, 1, 1]))



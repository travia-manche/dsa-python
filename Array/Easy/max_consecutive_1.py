"""
Given an array of 0 and 1, find the maximum consecutive 1 in the array
Input: [1,1,0,1,1,1]
Output: 3

Input: [0,1,1,0,0,1]
Output: 2
"""


def max_consecutive_1(arr):
    counter = 0
    maximum = 0

    for i in range(len(arr)):
        if arr[i] > 0:
            counter += 1
        else:
            counter = 0
        maximum = max(maximum, counter)
    return maximum


arr1 = [1, 1, 0, 1, 1, 1]
arr2 = [0, 1, 1, 0, 0, 1]
print(max_consecutive_1(arr1))
print(max_consecutive_1(arr2))

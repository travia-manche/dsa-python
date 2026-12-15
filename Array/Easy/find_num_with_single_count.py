"""
Given an array of duplicate entries, find an element which appears only once.

Input: arr1 = [1,3,2,1,2]
Output: 3

Time Complexity: O(N)
Space Complexity: O(1)
"""


def find_num_with_single_count(arr1):
    xorr = 0
    for i in range(len(arr1)):
        xorr ^= arr1[i]

    return xorr


print(find_num_with_single_count([1, 3, 2, 1, 2]))

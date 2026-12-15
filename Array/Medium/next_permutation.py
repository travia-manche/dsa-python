"""
Given an array we need to find the next big permutation of the combination.
Example:
Input: [1, 2, 3]
Output: [1, 3, 2]
Explanation: Permutation of [1,2,3] are [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1]
So the next big permutation of [1,2,3] is [1,3,2]
"""

from itertools import permutations


def next_permutation(arr):
    permutation_data = sorted(list(permutations(arr)))
    for i in permutation_data:
        if arr < list(i):
            return i

    return permutation_data[0]


print(next_permutation([1, 3, 2]))

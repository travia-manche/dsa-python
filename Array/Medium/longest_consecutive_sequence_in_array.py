"""
Given an array of size n, find the longest consecutive elements in it.
Example 1:
Input: [100, 4, 200, 1, 3, 2]
Output: 4 (1,2,3,4)

Example 2:
Input: [100, 4, 200, 1, 3, 2, 101, 102, 5, 1, 103]
Output: 5 (1,2,3,4,5)
"""


# Better Approach


def longest_consecutive_sequence(arr):
    sorted_arr = sorted(arr)
    min_val = sorted_arr[0]
    longest_seq = 1
    for i in range(1, len(sorted_arr)):
        if sorted_arr[i] == min_val+1:
            longest_seq += 1
            min_val = sorted_arr[i]

    return longest_seq


print(longest_consecutive_sequence([100, 4, 200, 1, 3, 2]))

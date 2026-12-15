"""
Given an array of size n, find element find the subarray with maximum sum
Example: [2, 3, 5, -2, 7, -4]
Output: 15 (2, 3, 5, -2, 7)

Time Complexity: O(n)
Space Complexity: O(1)
"""


# Better Approach
# Time Complexity: O(n^2)
# Space Complexity: O(1)


def max_sub_array(nums):

    max_sum = 0
    sum1 = 0
    for i in range(len(nums)):
        sum1 = nums[i]
        for j in range(i+1, len(nums)):
            sum1 += nums[j]
            if sum1 > max_sum:
                max_sum = sum1

    return max_sum


print(max_sub_array([2, 3, 5, -2, 7, -4]))


# Optimal Approach (Kadane's Algo)
# Time Complexity: O(n)
# Space Complexity: O(1)

def max_sub_array(nums):
    max_sum = float('-inf')
    sum1 = 0
    for i in range(len(nums)):
        sum1 += nums[i]
        if sum1 < 0:
            sum1 = 0
        max_sum = max(sum1, max_sum)
    return max_sum


print(max_sub_array([2, 3, 5, -2, 7, -4]))
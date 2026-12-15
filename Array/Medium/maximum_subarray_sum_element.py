"""
Given an array of size n, find element find the subarray with maximum sum
Example: [2, 3, 5, -2, 7, -4]
Output: 15 (2, 3, 5, -2, 7)

Time Complexity: O(n)
Space Complexity: O(1)
"""


# Optimal Approach (Kadane's Algo)
# Time Complexity: O(n)
# Space Complexity: O(1)

def max_sub_array_element(nums):
    max_sum = float('-inf')
    sum1 = 0
    start_index = 0
    end_index = 0
    for i in range(len(nums)):
        if sum1 == 0:
            start_index = i
        sum1 += nums[i]
        if sum1 > max_sum:
            sum1 += nums[i]
            end_index = i
        if sum1 < 0:
            sum1 = 0
        max_sum = max(sum1, max_sum)
    return nums[start_index: end_index + 1]


print(max_sub_array_element([2, 3, 5, -2, 7, -4]))

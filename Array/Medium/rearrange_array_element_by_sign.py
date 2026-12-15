"""
Given an array of positive and negative integers, we need to rearrange by positive and negative element alternately
Example:- First index has to be a positive integer
Input: [1,2,-4,-5]
Output: [1,-4,2,-5]
Time complexity : O(n)
Space complexity : O(n)
"""


def solution(nums):
    pos_index = 0
    neg_index = 1
    index = 0
    result_array = list()
    while index < len(nums):
        if nums[index] > 0:
            result_array.insert(pos_index, nums[index])
            pos_index += 2
        elif nums[index] < 0:
            result_array.insert(neg_index, nums[index])
            neg_index += 2
        index += 1

    return result_array


print(solution([1, 2, -4, -5, 7, 9, -2]))

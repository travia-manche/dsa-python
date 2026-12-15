"""
Given an array n element, need to find sub-array whose sum is equal to k.

Input:-
arr1 = [10, 5, 2, 7, 1, 9]
k = 15
Output: 4. (5,2,7,1)

Time Complexity: O(N^2) for better approach, O(N) for optimal approach
Space Complexity: O(1)
"""

# Better Approach


def longest_subarray_for_sum_k(arr, k):
    max_len = 0
    for i in range(len(arr)):
        j = i + 1
        count = 1
        sum1 = arr[i]
        while j < len(arr):
            if sum1 + arr[j] <= k:
                sum1 = sum1 + arr[j]
                count += 1
                j += 1
            elif sum1 + arr[j] > k:
                break
        if sum1 == k:
            max_len = max(max_len, count)

    return max_len


print(longest_subarray_for_sum_k([10, 5, 2, 6, 1, 1, 9], 15))


# Optimal Approach


def longest_subarray_for_sum_k(arr, k):
    sum_dict = {}
    max_len = 0
    sum_data = 0
    for i in range(len(arr)):
        sum_data += arr[i]
        if (sum_data - k) in sum_dict:
            max_len = max(max_len, i-sum_dict[sum_data - k])
        else:
            sum_dict[sum_data] = i

    return max_len


print(longest_subarray_for_sum_k([9, -3, 3, -1, 6, -5], 0))
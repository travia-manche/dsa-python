"""
Given an array of n elements, need to find the no of subarray whose sum is equal to k
Example:
Input: [3, 1, 2, 4], k = 6
Output: 2 (3,1,2) and (2,4)

Example 2:
Input: [1, 2, 3, 1, 1, 1, 1, 4, 2, 3], k = 3
"""


def count_subarray_sum_k(arr, k):
    sum_dict = {0: 1}
    pre_sum = 0
    count_sub = 0
    for i in range(len(arr)):
        pre_sum += arr[i]
        # if pre_sum == k:
        #     count_sub += 1
        #     if pre_sum in sum_dict:
        #         sum_dict[pre_sum] += 1
        #     else:
        #         sum_dict[pre_sum] = 1
        if pre_sum - k in sum_dict:
            if pre_sum in sum_dict:
                sum_dict[pre_sum] += 1
            else:
                sum_dict[pre_sum] = 1
            count_sub += sum_dict[pre_sum - k]

        else:
            sum_dict[pre_sum] = 1

    return count_sub


print(count_subarray_sum_k([1, 2, 3, -3, 1, 1, 1, 4, 2, -3], 3))


# Cleaner Code


def count_subarray_sum_k(arr, k):
    sum_dict = {0: 1}
    pre_sum = 0
    count_sub = 0

    for num in arr:
        pre_sum += num
        count_sub += sum_dict.get(pre_sum - k, 0)
        sum_dict[pre_sum] = sum_dict.get(pre_sum, 0) + 1

    return count_sub

"""
Given an array, and sum, check if a pair with given sum exists in array.
Input:-
arr = [2,6,5,8,11]
target = 14
Output: Yes
"""


def check_sum_pair(arr, target):
    sum_dict = dict()
    flag = False
    for num in arr:
        if target - num in sum_dict:
            flag = True
            break
        else:
            sum_dict[num] = target - num

    if flag:
        return True
    else:
        return False


print(check_sum_pair([2, 6, 5, 8, 11], 14))

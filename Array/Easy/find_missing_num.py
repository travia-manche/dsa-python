"""
Given an array with distinct elements starting from 0 to n.
Find the missing number.
Input: [8,3,7,1,5,4,2]
Output: 6
Input: [3,5,2,1]
Output: 4

Time Complexity: O(n)
Space Complexity: O(1)

Approach:- add all value of list. then substract it with len+1 sum
"""


def missing_num(lst):
    sum = 0
    for num in lst:
        sum += num
    total_sum = ((len(lst) + 1) * (len(lst) + 2)) // 2
    return total_sum - sum


print(missing_num([8, 3, 7, 1, 5, 4, 2]))

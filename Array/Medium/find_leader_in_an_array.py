"""
Given an array, will have to find the leader. The rightmost value is always the leader.
We will have to find all the elements which is greater than the right side leader.
Example 1:
Input: [4, 7, 1, 0]
Output: [7, 1, 0]

Example 2:
Input: [10, 22, 12, 3, 0, 6]
Output: [22, 12, 6]
"""


def find_leader_in_array(arr):
    leader_list = list()
    highest_element = arr[-1]
    leader_list.append(highest_element)
    for i in range(len(arr)-1, -1, -1):
        if arr[i] > highest_element:
            leader_list.append(arr[i])
            highest_element = arr[i]

    return leader_list[::-1]


print(find_leader_in_array([10, 22, 12, 3, 0, 6]))

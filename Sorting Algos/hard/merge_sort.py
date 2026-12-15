"""
Sort a list using insertion sort algorithm.

Input: [6,2,8,3,7,9,1,4,5]
Output: [1,2,3,4,5,6,7,8,9]
"""
"""
[6], [2]
[2, 6], [8]
[2, 6, 8] [3, 7]

Time Complexity: O(NLogN)
Space Complexity: O(N)

"""


def merge_list(lst, low, mid, high):
    temp_list = list()
    left, right = low, mid + 1
    while left <= mid and right <= high:
        if lst[left] <= lst[right]:
            temp_list.append(lst[left])
            left += 1
        else:
            temp_list.append(lst[right])
            right += 1

    while left <= mid:
        temp_list.append(lst[left])
        left += 1
    while right <= high:
        temp_list.append(lst[right])
        right += 1

    for i in range(low, high+1):
        lst[i] = temp_list[i-low]

    return lst


def merge_sort(lst, low, high):

    if low >= high:
        return lst[low]

    mid = (low + high) // 2
    merge_sort(lst, low, mid)
    merge_sort(lst, mid + 1, high)
    merge_list(lst, low, mid, high)

    return lst


print(merge_sort([6, 2, 8, 3, 7, 9, 1, 4, 5], 0, 8))

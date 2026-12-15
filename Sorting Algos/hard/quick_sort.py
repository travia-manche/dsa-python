"""
Sort a list using quick sort algorithm.

Input: [6,2,8,3,7,9,1,4,5]
Output: [1,2,3,4,5,6,7,8,9]
"""
"""

Time Complexity: O(NLogN)
Space Complexity: O(1)

"""


def swap_fun(lst, low, high):
    pivot = lst[low]
    i = low
    j = high
    while i < j:
        while lst[i] <= pivot and i < high:
            i = i + 1

        while lst[j] > pivot and j > low:
            j = j - 1

        if i < j:
            lst[i], lst[j] = lst[j], lst[i]

    lst[low], lst[j] = lst[j], lst[low]

    pivot_index = j
    return pivot_index


def quick_sort(lst, low, high):

    if low < high:
        partition_index = swap_fun(lst, low, high)
        quick_sort(lst, low, partition_index-1)
        quick_sort(lst, partition_index+1, high)

    return lst


print(quick_sort([6, 2, 8, 3, 7, 9, 1, 4, 5], 0, 8))




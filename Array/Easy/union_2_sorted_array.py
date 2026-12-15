"""
Find the Union of 2 sorted arrays
Input: [1,2,3,4], [2,3,4,5]
Output: [1,2,3,4,5]
"""


def union_array(arr1, arr2):
    union_list = list()
    i, j = 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            union_list.append(arr1[i])
            i += 1
        elif arr1[i] > arr2[j]:
            union_list.append(arr2[j])
            j += 1
        else:
            union_list.append(arr1[i])
            i += 1
            j += 1

    while i < len(arr1):
        union_list.append(arr1[i])
        i += 1
    while j < len(arr2):
        union_list.append(arr2[j])
        j += 1

    return union_list


print(union_array([1, 2, 3, 4], [2, 3, 4, 5]))
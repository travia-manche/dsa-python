"""
Given an n x n matrix filled with elements from 1 to n, rotate it by 90 degrees.
Example 1:
Input: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
"""

# Brute Force


def rotate_matrix(arr):
    row_len = len(arr)
    col_len = len(arr[0])
    rotated = [[0] * row_len for _ in range(row_len)]
    for i in range(row_len):
        for j in range(col_len):
            rotated[j][(row_len-1)-i] = arr[i][j]

    return rotated


print(rotate_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))


# Optimal Approach


def rotate_matrix(arr):
    row_len = len(arr)
    col_len = len(arr[0])
    for i in range(row_len):
        for j in range(col_len):
            arr[i][j] = arr[j][i]

    return [i[::-1] for i in arr]


print(rotate_matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
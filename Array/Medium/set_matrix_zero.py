"""
Given a matrix, if an element is 0, then all the element of that row and column should be zero.
Example 1:
Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]

Example 2:
Input: [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
"""


# Brute Force Solution
# Time Complexity: n^3

def mark_row(arr, i):
    col_length = len(arr[0])
    for index in range(col_length):
        if arr[i][index] != 0:
            arr[i][index] = -1


def mark_col(arr, j):
    for index in range(len(arr)):
        if arr[index][j] != 0:
            arr[index][j] = -1


def set_matrix_zero(arr):
    col_length = len(arr[0])
    for i in range(len(arr)):
        for j in range(col_length):
            if arr[i][j] == 0:
                mark_row(arr, i)
                mark_col(arr, j)

    for i in range(len(arr)):
        for j in range(col_length):
            if arr[i][j] == -1:
                arr[i][j] = 0

    return arr


print(set_matrix_zero([[1,1,1],[1,0,1],[1,1,1]]))


# Better Approach
# Time Complexity: n^2


def set_matrix_zero(arr):
    col_list = [1, 1, 1, 1]
    row_list = [1, 1, 1, 1]
    col_length = len(arr[0])
    for i in range(len(arr)):
        for j in range(col_length):
            if arr[i][j] == 0:
                if col_list[j] != 0:
                    col_list[j] = 0
                if row_list[i] != 0:
                    row_list[i] = 0

    for i in range(len(arr)):
        for j in range(col_length):
            if row_list[i] == 0 or col_list[j] == 0:
                arr[i][j] = 0

    return arr


print(set_matrix_zero([[0,1,2,0],[3,4,5,2],[1,3,1,5]]))

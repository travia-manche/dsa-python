"""
Given an n x n matrix filled with elements from each cell, print the spiral matrix
Example:
Input: [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
Output:
1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10
"""


def spiral_matrix(arr):
    row = len(arr)
    col = len(arr[0])
    top = 0
    bottom = row-1
    left = 0
    right = col-1
    final_answer = list()

    while top <= bottom and left <= right:
        for i in range(left, right+1):
            final_answer.append(arr[top][i])
        top += 1
        for i in range(top, bottom+1):
            final_answer.append(arr[i][right])
        right -= 1
        if top <= bottom:           # For condition like [[1,2,3,4,5]] Single row
            for i in range(right, left-1, -1):
                final_answer.append(arr[bottom][i])
            bottom -= 1
        if left <= right:           # For condition like [[1],[2],[3],[4],[5]] Single column
            for i in range(bottom, top-1, -1):
                final_answer.append(arr[i][left])
            left += 1

    return final_answer


print(spiral_matrix([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]))

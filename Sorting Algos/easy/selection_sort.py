"""
Sort a list using selection sort algorithm.

Input: [6,2,8,3,7,9,1,4]
Output: [1,2,3,4,6,7,8,9]

Time Complexity: O(N**2)
Space Complexity: O(N)
"""


def selection_sort(lst):
    for i in range(len(lst)):
        min_idx = i
        for j in range(i+1, len(lst)):
            if lst[j] < lst[min_idx]:
                min_idx = j

        lst[i], lst[min_idx] = lst[min_idx], lst[i]

        print(lst)

    print("------------------------------------------")
    print("Final Sorted List: ")
    return lst


print("Each Step of sorting per loop:-")
print(selection_sort([6, 2, 8, 3, 7, 9, 1, 4]))

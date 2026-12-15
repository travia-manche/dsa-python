"""
Sort a list using insertion sort algorithm.

Input: [6,2,8,3,7,9,1,4]
Output: [1,2,3,4,6,7,8,9]

Time Complexity: O(N**2)
Space Complexity: O(N)
"""


def insertion_sort(lst):
    for i in range(len(lst)):
        for j in range(i, 0, -1):
            if lst[j-1] > lst[j]:
                lst[j-1], lst[j] = lst[j], lst[j-1]

        print(lst)
    print("------------------------------------------")
    print("Final Sorted List: ")
    return lst


print("Each Step of sorting per loop:-")
print(insertion_sort([6, 2, 8, 3, 7, 9, 1, 4]))
# print(insertion_sort([1, 2, 4, 3, 5, 6, 7]))

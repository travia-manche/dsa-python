"""
Sort a list using bubble sort algorithm.

Input: [6,2,8,3,7,9,1,4]
Output: [1,2,3,4,6,7,8,9]

Time Complexity: O(N**2)
Space Complexity: O(N)
"""


def bubble_sort(lst):
    for i in range(len(lst)-1, 0, -1):
        flag = True
        for j in range(0, i-1):
            if lst[j] > lst[j+1]:
                lst[j+1], lst[j] = lst[j], lst[j+1]
                flag = False

        if flag:
            break
        print(lst)
    print("------------------------------------------")
    print("Final Sorted List: ")
    return lst


print("Each Step of sorting per loop:-")
print(bubble_sort([6, 2, 8, 3, 7, 9, 1, 4]))
# print(bubble_sort([1, 2, 4, 3, 5, 6, 7]))

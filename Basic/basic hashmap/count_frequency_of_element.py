"""
Check how many times each digit appears in the given list.
Ex:-
Input: [10, 5, 10, 15, 10, 5]
Output:
{
    10: 3
    5: 2
    15: 1
}
"""

frq_dict = dict()


def count_frequency_of_list_elements(nlist):
    for num in nlist:
        if num not in frq_dict.keys():
            frq_dict[num] = 1
        else:
            frq_dict[num] += 1
    return frq_dict


print(count_frequency_of_list_elements([10, 5, 10, 15, 10, 5]))
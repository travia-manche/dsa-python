"""
Check how many times each digit appears in the given list.
Ex:-
Input: [10, 5, 10, 15, 10, 5]
Output:
Max Frequency: 10
Min Frequency: 15
"""

frq_dict = dict()


def count_frequency_of_list_elements(nlist):
    for num in nlist:
        if num not in frq_dict.keys():
            frq_dict[num] = 1
        else:
            frq_dict[num] += 1

    max_frq = 0
    min_frq = len(nlist)
    max_elem = nlist[0]
    min_elem = nlist[len(nlist)-1]
    for key, value in frq_dict.items():
        if value > max_frq:
            max_frq = value
            max_elem = key
        if value < min_frq:
            min_frq = value
            min_elem = key

    print("Max Frequency: ", max_elem)
    print("Min Frequency: ", min_elem)


print(count_frequency_of_list_elements([10, 5, 10, 15, 10, 5]))
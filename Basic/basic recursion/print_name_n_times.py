"""
Print Name N Times using Recursion
no_of_times = 3
Output:
Vikram Vikram Vikram
"""


def print_name_n_times(name, count, no_of_times):
    if no_of_times == count:
        return
    print(name)
    print_name_n_times(name, count + 1, no_of_times)


print_name_n_times("Vikram", 0, 3)

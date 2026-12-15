"""
Print following pattern:-
size = 5

*
**
***
****
*****
****
**
*
for i in range(1, rows+1):
    print( "* " * i )

for i in range(rows - 1, 0, -1):
    print( "* " * i )
"""


def print_pattern(size):
    for i in range((size*2)):
        stars = i
        if i > size:
            stars = i - (i-size)*2
        for j in range(0, stars):
            print("*", end="")
        print()


print_pattern(5)



# *

# **

# ***

# ****

# *****

# ****

# **

# *

rows = 5

for i in range(1, rows + 1):
    print("* " * i)

for i in range(rows - 1, 0, -1):
    print("* " * i)


# Labeeb Farooqi
# HPO267
# 11432366

import math as m
import random as r

rand_num = r.randint(1, 10000)
sqrt_num = m.sqrt(rand_num)

# Checks if sqrt_num is a whole number by comparing it to its integer square root
if m.isqrt(rand_num)  == m.sqrt(rand_num):
    bonus_msg = ", and it is also a perfect square"
else:
    bonus_msg = ""

#Uses a formatted string to use variables in  one string
print(f"Your random number is {rand_num}{bonus_msg}.")


# Task 1:Write 'tuition_fee_ledger.py' in a folder named 'tuition_fee_ledger' that creates the daily
#  fee collection of a fictional tuition class for 30 days using `random.seed(21)` and
#  `random.randint(500, 5000)`, then builds a `prefix` list of running totals in one loop, 
# with `prefix[0]` equal to 0 and `prefix[i]` the total of the first i days. 
# Print the first 7 values of both lists.


import random
import time 
random.seed(21)



Daily_fees = []

for i in range(1,31):
    Daily_fees.append(random.randint(500,5000))

prefix = [0] * (len(Daily_fees) + 1)

prefix[0] = 0

for i in range (1,len(Daily_fees)):
    prefix[i] = prefix[i-1] + Daily_fees[i]

# print(Daily_fees[:7])

# print(prefix[:7])


#Task 2. Add `range_total(prefix, first_day, last_day)` that returns the total collected from first_day to last_day
#  (1-based, both included) using one subtraction. Print 'Invalid range' if first_day is below 1, last_day
#  is above 30 or first_day is bigger than last_day. Test days 1 to 30, 8 to 14, 15 to 15 and 20 to 10.

def range_total(prefix,first_day,last_day):
    if first_day < 1 or last_day > 30 or first_day > last_day:
        return "Invalid Range"
    return prefix[last_day] - prefix[first_day-1]
print(range_total(prefix,1,30))
print(range_total(prefix,8,14))
print(range_total(prefix,15,15))
print(range_total(prefix,20,10))

# Task 3.Create a ledger of 20000 days and 5000 random day ranges. Time answering all ranges once with a
#  loop that adds each day, and once with `range_total`, then print both times and confirm both give 
# the same grand total of answers. Constraint: Build the prefix list once, outside the timed query loop.

days = []
for i in range(1,20000):
    days.append(random.randint(500,5000))

total_sum = [0]

for i in days:   #55070090
    total_sum.append(total_sum[-1]+i)

print(total_sum)  # prefix sum  (prefix = prefix[i-1] + arr[i])


random_ranges = []
for i in range(1,5000):
    L = random.randint(0,19999)
    R = random.randint(L,19999)
    random_ranges.append((L,R))









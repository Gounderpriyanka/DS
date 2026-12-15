# Task 1:Write 'tuition_fee_ledger.py' in a folder named 'tuition_fee_ledger' that creates the daily
#  fee collection of a fictional tuition class for 30 days using `random.seed(21)` and
#  `random.randint(500, 5000)`, then builds a `prefix` list of running totals in one loop, 
# with `prefix[0]` equal to 0 and `prefix[i]` the total of the first i days. 
# Print the first 7 values of both lists.


import random
random.seed(21)



Daily_fees = []

for i in range(1,31):
    Daily_fees.append(random.randint(500,5000))

prefix = [0] * (len(Daily_fees) + 1)

prefix[0] = 0

for i in range (1,len(Daily_fees)):
    prefix[i] = prefix[i-1] + Daily_fees[i]

print(Daily_fees[:7])

print(prefix[:7])
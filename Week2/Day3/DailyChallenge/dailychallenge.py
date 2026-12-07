#Daily Challenge Advanced Algorithm
# week 2 day 3
#Here is a python code that generates a list of 20000 random numbers, called list_of_numbers, and a target number.
import random

list_of_numbers = [random.randint(0, 10000) for _ in range(20000)]

target_number   = 3728
# create a program that finds, within list_of_numbers all the pairs of number that sum to the target number
pairs = set ()
# create a empty set of pairs, for when we correct the duplicates
# a set doesnt allow duplicates thats why we use it instead of a list for no repeated pairs 
#finding two numbers that add up to 3728
for number in list_of_numbers:
    missing_number = target_number - number 
    if missing_number in list_of_numbers:
        pairs.add((number, missing_number))
print (pairs)

#to see the first 10 pairs use slicing
print (list(pairs)[:5])

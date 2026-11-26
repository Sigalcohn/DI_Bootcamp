# finding pair numbers
import random

list_of_numbers = [random.randint(0, 10000) for _ in range(20000)]

target_number   = 3728
#The exercise is asking you to find two numbers from the list that, when added together, equal 3728.
pairs = [] # create an empty list for the pairs to not repeat
#A program that automatically finds those pairs for you, because checking 20,000 numbers manually would take too long.

for number in list_of_numbers:
    second_number = target_number - number

    if second_number in list_of_numbers:
        print(number, second_number)
# Avoid using the same list element twice
        if number == second_number and list_of_numbers.count(number) < 2:
            continue

        # Check that the pair has not already been found
        if (number, second_number) not in pairs and (second_number, number) not in pairs:

            # Add the pair to the list
            pairs.append((number, second_number))

            # Print the pair
            print(number, second_number)

# Print the total number of pairs found
print("Total pairs:", len(pairs))
import random

random_numbers = []

# create list with 10 random numbers between 1 and 100
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# iterate through the list using index
for i in range(len(random_numbers)):

    # if number is even
    if random_numbers[i] % 2 == 0:
        # replace even number with its double value
        random_numbers[i] = random_numbers[i] * 2
    else:
        # if number is odd
        # replace it with its negative counterpart
        random_numbers[i] = -random_numbers[i]

# print final listtt
print(random_numbers)
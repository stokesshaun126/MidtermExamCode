import random

random_numbers = []

# make the list of 10 random numbers
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# we are searching through the list of numbers
for i in range(len(random_numbers)):

    # now we are finding the ones greater than 80, and replacing them with their negative versions
    if random_numbers[i] > 80:
        random_numbers[i] = -random_numbers[i]

    # now we are looking for the numbers that are lower than 40, and replacing them with the sum of their digits
    elif random_numbers[i] < 40:
        num = random_numbers[i]

        # this is taking all the numbers <40 and mechanically adding their digits (e.g., 3+9 as seen in the question)
        tens = num // 10
        ones = num % 10

        random_numbers[i] = tens + ones

# print the list of 10 numbers after the actions are applied to them
print(random_numbers)
import math
import random
import datetime

# Generate random number
random_number = random.randint(1, 100)
print("Random number between 1 and 100:", random_number)

current_datetime = datetime.datetime.now()
print("Current date and time:", current_datetime)

number = int(input("Enter a number: "))
square_root = math.sqrt(number)

print("The square root of", number, "is:", square_root)

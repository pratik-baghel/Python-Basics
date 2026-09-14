import math

def prime_range(number):
    if number <= 1:
        return False
    limit = int(math.sqrt(number))

    for i in range (2, limit + 1):
        if number % i == 0:
            return False
    return True

lower_bound = 1
upper_bound = 100

print(f"Prime number between {lower_bound} and {upper_bound}: ")
for number in range(lower_bound, upper_bound + 1):
    if prime_range(number):
        print(number, end= " ")
print()

# OUTPUT
# Prime number between 1 and 100: 
# 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97 
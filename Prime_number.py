import math

def is_prime(number):
    if number <= 1:
     return False

    limit = int(math.sqrt(number))

    for i in range(2, limit + 1):
       if number % i == 0:
          return False
    return True
     
user_input = int(input("Enter a number: "))

if is_prime(user_input):
   print(f"{user_input} is a Prime number.")
else:
    print(f"{user_input} is not a Prime number.")

# OUTPUT
#Enter a number: 2
#2 is a Prime number.
#Enter a number: 1
#1 is not a Prime number.
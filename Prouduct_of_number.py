def product_digits(number):
    if number == 0:
     return 0
    product = 1 
    number = abs(number)

    while number > 0:
        digit = number % 10
        product = product * digit
        number //= 10
    return product
user_input = int(input("Enter a Whole number: "))
result = product_digits(user_input)
print(f"The product of number is: {result}")

# OUTPUT 
#Enter a Whole number: 453
#The product of number is: 60
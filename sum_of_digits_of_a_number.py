def sum_of_digits(number):
    total_sum = 0 
    number = abs(number)

    while number > 0 :
        total_sum = total_sum +  (number ) % 10
        number = number // 10 
    return total_sum 
result = sum_of_digits(int(input("Enter a Whole number: ")))

print(f"The sum of the digits is: {result}")


# OUTPUT
#Enter a Whole number: 456
#The sum of the digits is: 15
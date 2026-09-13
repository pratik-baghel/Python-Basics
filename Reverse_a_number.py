def reverse_number(number):
    reverse_number = 0

    is_negative = number<0 
    number = abs(number)

    while number > 0 :
        last_digit = number % 10
        reverse_number = (reverse_number * 10) + last_digit
        number //= 10

    return -reverse_number if is_negative else reverse_number

user_input = int(input("Enter a Whole number: "))
result = reverse_number(user_input)
print(f"The reversed number is: {result}")

# OUTPUT
#Enter a Whole number: 456
#The reversed number is: 654
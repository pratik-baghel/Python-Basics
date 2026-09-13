def is_palindrome(number):
    if number < 0:
        return False

    original = number 
    reversed_num = 0

    while number > 0 :
        digit = number % 10
        reversed_num = (reversed_num * 10) + digit 
        number //= 10
    return original == reversed_num 
user_input = int(input("Enter a number: "))
if is_palindrome(user_input):
    print(f"True! {user_input} is a Palindrome.")
else: 
    print(f"False! {user_input} is not a Palindrome.")

# OUTPUT
# Enter a number: 131
# True! 131 is a Palindrome.
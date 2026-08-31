num = int(input("Enter a number: "))

original_num = num
factorial = 1 
steps = ""
while num>=1:
    factorial *= num 
    if num ==1 :
        steps += "1"
    else:
        steps += f"{num} x "
    num -=1
print(f"{original_num}! = {steps} = {factorial}")
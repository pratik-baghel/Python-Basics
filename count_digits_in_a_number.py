def count_number(num):
 return len(str(abs(num)))

user_num = int(input("Enter a number: "))
result = count_number(user_num)
print("Total digits: ",result)


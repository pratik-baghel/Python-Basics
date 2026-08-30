# Sum of first N natural numbers
def sum_formula(n):
    return (n * (n + 1)) // 2
n = int(input("Enter the value of n: "))
print(f"The sum of first {n} natural number is {sum_formula(n)}") 
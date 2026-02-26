print("Hello to the calculator!")

num1 = float(input("num1: "))
num2 = float(input("num2: "))

solution_add = num1 + num2
solution_sub = num1 - num2
solution_mul = num1 * num2

print(f'addition: {solution_add}')
print(f'subtraction: {solution_sub}')
print(f'multiplication: {solution_mul}')
if num2 != 0:
    solution_div = num1 / num2
    print(f'division: {solution_div}')
else: 
    print("division by zero is not allowed")
    
    operator = input("choose( +, -, *, /): ")
number_one = bool(input('enter a number '))
number_two = bool(input('enter another number '))
operation = input('eneter an operation to be carried out. Either "+", "-" or "*" ')

sum = number_one + number_two
difference = number_one - number_two
product = number_one + number_two
division = number_one / number_two

if operation == '+':
    print(sum)

elif operation == '-':
    print(difference)

elif operation == '*':
    print(product)

elif operation == '/':
    print(division)
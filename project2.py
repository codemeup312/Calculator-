# Write a calculator code

# This line prints The welcome message when the program starts
print("Welcome to my Tomiwa calculator")

# Ask the user to enter two numbers
# int() is used to convert the input from text to a number becaue it returns a string
first_number = int(input('enter first number: '))
second_number = int(input('enter second number: '))

# Ask the user what operation they want to perform
# No int() needed here because phyton uderstand the symbol
operator = input('operator type btw + - * /: ')

# Check if the user typed '+' and if so, add the two numbers and print the result
if operator == '+':
    print('the addition of', first_number, '+', second_number, 'is', first_number + second_number)

# Check if the user typed '-' and if so, subtract the two numbers and print the result
if operator == '-':
    print('the subtraction of', first_number, '-', second_number, 'is', first_number - second_number)

# Check if the user typed '*' and if so, multiply the two numbers and print the result
if operator == '*':
    print('the multiplication of', first_number, '*', second_number, 'is', first_number * second_number)

# Check if the user typed '/'
if operator == '/':
    # Before dividing, check if the second number is zero
    # Dividing by zero is impossible in maths, so we show an error
    if second_number == 0:
        print("Error: cannot divide number by zero")
    # If the second number is not zero, it is safe to divide
    else:
        print('the division of', first_number, '/', second_number, 'is', first_number / second_number)
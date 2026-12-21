# Ask the user for two numbers and convert them to integers
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

# Calculate the sum of the two numbers
total = first_number + second_number

# Check if the total is even or odd and display the result
if total % 2 == 0:
    print("The total is even")
else:
    print("The total is odd")

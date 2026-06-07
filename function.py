# Function to check positive, negative, or zero

def check_number(num):
    if num > 0:
        print("Positive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")

number = int(input("Enter a number: "))

check_number(number)
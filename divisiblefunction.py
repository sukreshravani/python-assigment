# Function to check divisibility by 5

def check_divisible_by_5(num):
    if num % 5 == 0:
        print("Number is divisible by 5")
    else:
        print("Number is not divisible by 5")

number = int(input("Enter a number: "))

check_divisible_by_5(number)
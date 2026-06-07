# Function to check prime number

def check_prime(num):
    if num <= 1:
        print("Not a prime number")
        return

    for i in range(2, num):
        if num % i == 0:
            print("Not a prime number")
            return

    print("Prime number")

number = int(input("Enter a number: "))

check_prime(number)
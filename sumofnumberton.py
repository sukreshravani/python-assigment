# Function to calculate sum from 1 to n

def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total

number = int(input("Enter a number: "))

result = sum_to_n(number)

print("Sum of numbers from 1 to", number, "is:", result)
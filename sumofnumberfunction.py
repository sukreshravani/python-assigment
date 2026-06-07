# Function to calculate sum from 1 to 100

def sum_1_to_100():
    total = 0
    for i in range(1, 101):
        total = total + i
    return total

result = sum_1_to_100()

print("Sum of numbers from 1 to 100 is:", result)
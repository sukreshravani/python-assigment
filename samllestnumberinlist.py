# Program to find the smallest element in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("List is:", numbers)
print("Smallest element is:", smallest)
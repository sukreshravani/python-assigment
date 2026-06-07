# Program to calculate sum of all elements in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

total = 0

for num in numbers:
    total = total + num

print("List is:", numbers)
print("Sum of all elements is:", total)
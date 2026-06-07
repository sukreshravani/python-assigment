# Program to count even numbers in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67, 8, 20]

count = 0

for num in numbers:
    if num % 2 == 0:
        count = count + 1

print("List is:", numbers)
print("Number of even elements is:", count)
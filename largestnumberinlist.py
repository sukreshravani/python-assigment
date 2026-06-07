# Program to find the largest element in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("List is:", numbers)
print("Largest element is:", largest)
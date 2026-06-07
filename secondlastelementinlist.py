# Program to find the second largest element in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

largest = numbers[0]
second_largest = numbers[0]

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

print("List is:", numbers)
print("Second largest element is:", second_largest)
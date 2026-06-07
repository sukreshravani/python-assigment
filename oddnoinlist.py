# Program to create a list of odd numbers from an existing list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67, 8, 20]

odd_numbers = []

for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)

print("Original list:", numbers)
print("Odd numbers list:", odd_numbers)
# Program to reverse a list without using built-in reverse()

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

reversed_list = []

for i in range(len(numbers) - 1, -1, -1):
    reversed_list.append(numbers[i])

print("Original list:", numbers)
print("Reversed list:", reversed_list)
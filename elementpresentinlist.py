# Program to check whether an element exists in a list

numbers = [12, 45, 7, 89, 23, 56, 90, 34, 11, 67]

element = int(input("Enter the element to search: "))

found = False

for num in numbers:
    if num == element:
        found = True
        break

print("List is:", numbers)

if found:
    print("Element exists in the list")
else:
    print("Element does not exist in the list")
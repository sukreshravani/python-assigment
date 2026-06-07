# Program to remove a key-value pair from a dictionary

student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune"
}

print("Original dictionary:", student)

key = input("Enter the key to remove: ")

if key in student:
    del student[key]
    print("Key removed successfully")
else:
    print("Key not found in dictionary")

print("Updated dictionary:", student)
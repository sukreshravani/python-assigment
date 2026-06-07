# Program to check whether a key exists in a dictionary

student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune"
}

key = input("Enter the key to search: ")

if key in student:
    print("Key exists in the dictionary")
else:
    print("Key does not exist in the dictionary")
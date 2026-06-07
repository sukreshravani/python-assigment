# Program to print all keys and their corresponding values in a dictionary

student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune",
    "college": "PCP"
}

print("Dictionary:", student)
print("Keys and Values:")

for key in student:
    print(key, ":", student[key])
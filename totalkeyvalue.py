# Program to count total number of key-value pairs in a dictionary

student = {
    "name": "Rahul",
    "age": 20,
    "city": "Pune",
    "college": "PCP"
}

print("Dictionary:", student)

count = 0

for key in student:
    count = count + 1

print("Total number of key-value pairs:", count)
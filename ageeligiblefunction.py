# Function to check voting eligibility

def check_vote(age):
    if age >= 18:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")

person_age = int(input("Enter age: "))

check_vote(person_age)
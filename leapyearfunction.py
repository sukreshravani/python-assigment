# Function to check leap year

def check_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print("Leap year")
    else:
        print("Not a leap year")

y = int(input("Enter a year: "))

check_leap_year(y)
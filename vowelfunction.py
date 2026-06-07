# Function to check vowel or consonant

def check_vowel_consonant(ch):
    if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
        print("Vowel")
    else:
        print("Consonant")

char = input("Enter a character: ")

check_vowel_consonant(char)
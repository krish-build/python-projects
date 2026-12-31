import secrets
import string

def generate_password(number_of_times, characters,password_length):
    for i in range(number_of_times):
        password = []
        for j in range(password_length):
            character = secrets.choice(characters)
            password.append(character)
        print("".join(password))

valid_number_of_times = False
while not valid_number_of_times:
    try:
        number_of_times = int(input("How many passwords would you like to generate? "))
    except ValueError:
        print("Please enter a valid number.")
    else:
        if number_of_times <= 0:
            print("Number of passwords must be a positive integer.")
        else:
            valid_number_of_times = True


characters = ""
while characters == "":
    choice = input("Include uppercase letters? (yes/no): ").lower()
    if choice == "yes":
        characters += string.ascii_uppercase

    choice = input("Include lowercase letters? (yes/no): ").lower()
    if choice == "yes":
        characters += string.ascii_lowercase

    choice = input("Include digits? (yes/no): ").lower()
    if choice == "yes":
        characters += string.digits

    choice = input("Include punctuation? (yes/no): ").lower()
    if choice == "yes":
        characters += string.punctuation

    if characters == "":
        print("You must select at least one character type. Please try again.")

password=[]

valid_password_length = False
while not valid_password_length:
    try:
        password_length = int(input("Enter the password length: "))
    except ValueError:
        print("Please enter a valid number.")
    else:
        if password_length <= 0:
            print("Password length must be a positive integer.")
        else:
            valid_password_length = True
    

generate_password(number_of_times,characters,password_length)

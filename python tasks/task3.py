import random
import string

length= int(input("what is the length of the password"  ))  # Get password length from user

def generatepass(length):
    if length<4:
         print("the length must be greater than or equal 4")  # Password length validation
         exit()
    lowercase=string.ascii_lowercase  # All lowercase letters
    uppercase=string.ascii_uppercase  # All uppercase letters
    digits=string.digits              # All digits 0-9
    special=string.punctuation       # Special characters like !,@,# etc.

    # Ensure password contains at least one lowercase, uppercase, digit, and special char
    password=[random.choice(lowercase),random.choice(uppercase),random.choice(digits),random.choice(special) ]

    characters=lowercase + uppercase + digits + special  # All allowed characters

    for i in range(length-4):
         password.append(random.choice(characters))  # Fill rest of password randomly

    return (password)  # Return password list

print("your password is ", generatepass(length) )  # Print the generated password



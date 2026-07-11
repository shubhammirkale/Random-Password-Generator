import random
import string

password_length = int(input("Enter your password length: "))

characters = string.ascii_letters + string.digits + string.punctuation+string.special

password = ""

for i in range(password_length):
    password += random.choice(characters)

print("Your generated password is:", password)
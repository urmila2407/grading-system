import random

# Characters to choose from
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

# Password length
length = int(input("Enter password length: "))

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)
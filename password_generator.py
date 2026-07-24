import random

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "01234567789"
symbols = "@#$%^&*"

all_characters = letters + numbers + symbols

lenght = int(input("Enter password lenght:"))

password = ""
for i in range(lenght):
    password = password + random.choice(all_characters)
    
    
print("Generated Password:", password)    
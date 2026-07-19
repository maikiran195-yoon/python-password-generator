import random
print("==========PASSWORD GENERATOR===========")
characters="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVW0123456789!@#$%^&*?"
length=int(input("enter password length:"))
password = ""
for i in range(length):
    password=password+random.choice(characters)
print("Generated password:", password)



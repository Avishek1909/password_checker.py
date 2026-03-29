import re
import random
import string

password = input("Enter your password  ")

score = 0

if len(password) >= 8:
    score += 1

if re.search(r"[A-Z]",password):
    score += 1

if re.search(r"[a-z]",password):
    score += 1

if re.search(r"[0-9]",password):
    score += 1

if re.search(r"[!@#$%^&*(),.?\":|<>]",password):
    score += 1

lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
special = "!@#$%^&*"

all_chars = lower + upper + digits + special

suggested_password = "".join(random.choice(all_chars)for i in range (12))


if score <= 2:
    print("Weak Password")
    print("Suggested Strong Password", suggested_password)
elif score <= 4:
    print ("Medium Password")
    print("Suggested Strong Password", suggested_password)
else:
    print("Strong Password")
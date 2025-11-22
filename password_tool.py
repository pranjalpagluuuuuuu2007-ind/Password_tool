import random
import string
#password strenght checker
def check_strenght(password):
    score = 0
    if len(password)>=8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if score <= 2:
        return "weak password"
    elif score == 3 or score == 4:
        return "medium password"
    else:
        return "strong password"
#password generator
def generate_password(lenght):
    
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters))
    for i in range(lenght):
        password += random.choice(characters)
    return password
#main program
print("PASSWORD TOOL")
print("1.Check Password Strenght" )
print("2.Generate Password")
choice = input("Enter your choice (1 or 2):" )
if choice =="1":
    password = input("Enter Password to check strenght:")
    print("Strenght:", check_strenght(password))
elif choice=="2":
    lenght=int(input("enter the password lenght:"))
    print("generate password:", generate_password(lenght))
else:
    print("Invalid choice!")

# Exercise 1: Profile Card

full_name = input("What is your full name?: ")
age = int(input("How old are you?: "))
city = input("Which city do you live in?: ")
language = input("Favourite programming language?: ")

next_birthday_age = age + 1

print("=" * 40)
print(f" {full_name}")
print(f" {city}")
print(f" Codes in: {language}")
print(f" Turning {next_birthday_age} on the next birthday")
print("=" * 40)

# Bonus: height in metres, printed to two decimal places
height = float(input("What is your height in metres?: "))
print(f" Height: {height:.2f}m")
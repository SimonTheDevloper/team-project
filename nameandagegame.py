
def calculateDays(age):
    return age * 365

name = input("What is your name?")
age = int(input(f"Hello {name}! Please enter your age..."))
if age <= 18:
    print("You are underage!")
else:
    print("You are of full age")

print("Your age is in 5 years is:", age + 5)

print(f"You are  {calculateDays(age)} days old!")

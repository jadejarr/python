print("Program to check if a number is Positive or Negative")

choice = 1

while choice != 0:
    number = int(input("Enter a Number: "))

    if number > 0:
        print("The Number", number, "is Positive")
    elif number < 0:
        print("The Number", number, "is Negative")
    else:
        print("The Number is Zero")

    choice = int(input("Do you wish to continue? (1/0): "))

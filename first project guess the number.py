import random

target = random.randint(1,100)

while True:
    userchoice = int(input("Guess the target or Quit (Q) : "))
        
    if(userchoice == "Quit"):
            print("Your chose to quit the number.")
            break
    try:
        userchoice = int(userchoice)
        if(userchoice == target):
            print("Success : correct Guess!!" )
            break
        elif(userchoice<target):
            print("your number was too small. Take a bigger guess...")
        else:
            print("your number was too big . Take a smaller guess...")
    except ValueError:
        print("Please enter a valid number or Q to quit !")


print("-----GAME OVER-----")
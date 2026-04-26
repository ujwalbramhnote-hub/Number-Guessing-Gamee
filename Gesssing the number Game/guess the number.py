import random
target= random.randint(1,100)

while True:
    userchoise=input("Guess the target OR Quit: ")
    if(userchoise == "Quit"):
        break
    userchoise = int(userchoise)

    if(userchoise == target):
        print("Success: correct guess...")
        break
    elif(userchoise < target):
        print("Your number was too small. Take a bigger guess....")
    else:
        print("Your number wass too bigg. take a smaller guess...")

print(".....GAME IS OVER....")

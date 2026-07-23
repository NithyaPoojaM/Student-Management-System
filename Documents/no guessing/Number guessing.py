import random
a= random.randint(1,100)
print("Welcome to the Number Guessing Game")
print("Enter a number from 1 to 100")
while True:
    while True:   
        b=int(input("Enter your guess: "))
        if b<a and b>=1:
            print("Random number is greater")
        elif b>a and b<=100:
            print("Random number is smaller")
        elif b==a:
            print("Congradulations!!!!")
            print("You found the number")
            break
        else:
            print("Enter a number from 1 to 100")
    p=input("If you want to play again enter Y:") 
    if p=="Y":
        pass 
    else:
        break
print("Thank You")
print("Have a nice day")






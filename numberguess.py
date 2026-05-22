import random
playing=True
number=str(random.randint(0,9))
print(number)

print("Guess the number between 0 and 9")

while playing:
    guess=input("Give me your guess:")
    if number==guess:
        print("You win the game")
        print("The number was",number)
        break

    else:
        print("Try again")


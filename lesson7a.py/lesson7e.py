import random

computer = random.randint(1 , 10)

print("You must guess the computer's number from 1-10, you get 3 guesses")

guess1 = int(input("What is your first guess? "))

if 1 <= guess1 <= 10:
    if guess1 < computer:
        print("Higher")
    elif guess1 == computer:
        print("You got it first try!")
    elif guess1 > computer:
        print("Lower")
else:
    print("Not inbetween 1 and 10")

if guess1 != computer:
    guess2 = int(input("What is your second guess? "))

    if 1 <= guess1 <= 10:
        if guess2 < computer:
            print("Higher")
        elif guess2 == computer:
            print("You got it second try, nice.")
        elif guess2 > computer:
            print("Lower")
    else:
        print("Not inbetween 1 and 10")

    if guess2 != computer:
        guess3 = int(input("What is your third guess? "))

        if 1 <= guess1 <= 10:
            if guess3 != computer:
                print(f"You lose the number was {computer}")
            elif guess3 == computer:
                print("Third try, lucky")
        else:
            print("Not inbetween 1 and 10")

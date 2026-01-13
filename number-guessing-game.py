import random
random = random.randint(1, 20)
guess = 0

print("I'm thinking of a number between 1 and 20")
while True:
    number = int(input("Take a guess: "))
    guess += 1

    if number > random:
        print("Too high")
    elif number < random:
        print("Too low")
    else: 
        print(f"Correct! You guessed the number in {guess} tries")
        break

    


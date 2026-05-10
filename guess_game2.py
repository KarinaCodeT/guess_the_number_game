import random
secret_number = random.randint(1, 10)
guess = 0
while guess != secret_number:
    guess = int(input("Guess the number (1-10): "))
if guess == secret_number:
    print("Correct! You win!")
else:
    print("Wrong! Try again.")
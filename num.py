secret = int(input("Player 1, Enter Secret Number: "))


low = 1
high = 100

while True:
    print(f"\nGuess the number between {low} and {high}")
    guess = int(input("Player 2, Enter Guess: "))

    if guess == secret:
        print("Correct! You guessed the number.")
        break

    elif guess < secret:
        print("Greater than", guess)
        low = guess + 1

    else:
        print("Lower than", guess)
        high = guess - 1
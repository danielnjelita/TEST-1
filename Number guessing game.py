import random

def main():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    target = random.randint(1, 100)
    attempts = 0
    max_attempts = 10

    while attempts < max_attempts:
        attempts += 1
        guess_text = input(f"Attempt {attempts}/{max_attempts}. Enter your guess: ")

        if not guess_text.isdigit():
            print("Please enter a valid integer between 1 and 100.")
            attempts -= 1
            continue

        guess = int(guess_text)
        if guess < 1 or guess > 100:
            print("Your guess must be between 1 and 100.")
            attempts -= 1
            continue

        if guess < target:
            print("Too low. Try again.")
        elif guess > target:
            print("Too high. Try again.")
        else:
            print(f"Congratulations! You guessed the number {target} in {attempts} attempts.")
            break

    else:
        print(f"Sorry, you did not guess the number. The correct number was {target}.")


if __name__ == "__main__":
    main() 
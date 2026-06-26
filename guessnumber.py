import random


def choose_difficulty():
    print("\nChoose Difficulty")
    print("-" * 25)
    print("1. Easy   (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard   (1 - 500)")

    while True:
        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":
            return 50
        elif choice == "2":
            return 100
        elif choice == "3":
            return 500
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


def play_game():
    limit = choose_difficulty()
    secret_number = random.randint(1, limit)
    attempts = 0

    print("\n" + "=" * 45)
    print("        GUESS THE NUMBER GAME")
    print("=" * 45)
    print(f"I have selected a number between 1 and {limit}.")
    print("Try to guess it!")
    print("=" * 45)

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1

            if guess < 1 or guess > limit:
                print(f"Please enter a number between 1 and {limit}.")
                continue

            if guess < secret_number:
                print("Too Low! Try a Higher Number.")

            elif guess > secret_number:
                print("Too High! Try a Lower Number.")

            else:
                print("\nCongratulations!")
                print(f"You guessed the correct number: {secret_number}")
                print(f"Attempts Taken: {attempts}")

                if attempts == 1:
                    print("Excellent! First attempt!")
                elif attempts <= 5:
                    print("Great Job!")
                elif attempts <= 10:
                    print("Good Work!")
                else:
                    print("You finally got it!")

                break

        except ValueError:
            print("Invalid input! Please enter numbers only.")


def main():
    print("=" * 50)
    print("         WELCOME TO GUESS THE NUMBER")
    print("=" * 50)

    while True:
        play_game()

        print("\n" + "-" * 30)
        again = input("Do you want to play again? (y/n): ").lower()

        if again != "y":
            print("\nThank you for playing!")
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
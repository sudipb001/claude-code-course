import random

DIFFICULTIES = {
    "1": ("Easy", 50, 10),
    "2": ("Medium", 100, 7),
    "3": ("Hard", 200, 5),
}


def choose_difficulty():
    print("Choose a difficulty:")
    print("1. Easy   (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard   (1-200, 5 attempts)")

    while True:
        choice = input("Enter 1, 2, or 3: ").strip()
        if choice in DIFFICULTIES:
            return DIFFICULTIES[choice]
        print("Please enter 1, 2, or 3.")


def main():
    name, upper_bound, max_attempts = choose_difficulty()
    target = random.randint(1, upper_bound)

    print(f"{name} mode: I'm thinking of a number between 1 and {upper_bound}. You have {max_attempts} attempts to guess it.")

    for attempt in range(1, max_attempts + 1):
        while True:
            raw_guess = input(f"Attempt {attempt}/{max_attempts}: ")
            try:
                guess = int(raw_guess)
                break
            except ValueError:
                print("That's not a number. Please enter a whole number.")

        if guess == target:
            print(f"Correct! The number was {target}.")
            break
        elif guess < target:
            print("Higher.")
        else:
            print("Lower.")
    else:
        print(f"Out of attempts! The number was {target}.")


if __name__ == "__main__":
    main()

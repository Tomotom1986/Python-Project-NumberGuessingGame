import random

def display_welcome():
    """Display welcome message and game rules"""
    print("=" * 50)
    print("Welcome to the Number Guessing Game!")
    print("=" * 50)
    print("\nI'm thinking of a number between 1 and 100.")
    print("You have 10 attempts to guess it correctly.")
    print("Let's see if you can find it!\n")

def get_user_guess(attempt_num):
    """Get and validate user's guess"""
    while True:
        try:
            guess = int(input(f"Attempt {attempt_num}: Enter your guess: "))
            if 1 <= guess <= 100:
                return guess
            else:
                print("Please enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def provide_feedback(guess, target, attempts_left):
    """Provide feedback based on the guess"""
    if guess < target:
        print(f"Too low! Try a higher number.")
    else:
        print(f"Too high! Try a lower number.")
    
    if attempts_left > 0:
        print(f"You have {attempts_left} attempt(s) remaining.\n")

def play_game():
    """Main game logic"""
    # Generate random number between 1 and 100
    target_number = random.randint(1, 100)
    max_attempts = 10
    attempts_used = 0
    
    display_welcome()
    
    # Game loop
    for attempt in range(1, max_attempts + 1):
        attempts_used = attempt
        guess = get_user_guess(attempt)
        
        # Check if guess is correct
        if guess == target_number:
            print("\n" + "=" * 50)
            print(f"🎉 Congratulations! You guessed it right!")
            print(f"The number was {target_number}")
            print(f"You won in {attempts_used} attempt(s)!")
            print("=" * 50)
            return True
        else:
            attempts_left = max_attempts - attempt
            provide_feedback(guess, target_number, attempts_left)
    
    # If all attempts are used
    print("\n" + "=" * 50)
    print("Game Over! You've used all your attempts.")
    print(f"The correct number was {target_number}")
    print("Better luck next time!")
    print("=" * 50)
    return False

def main():
    """Main function to run the game with replay option"""
    while True:
        play_game()
        
        # Ask if user wants to play again
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != 'yes':
            print("\nThank you for playing! Goodbye! 👋")
            break
        print("\n")

# Run the game
if __name__ == "__main__":
    main()
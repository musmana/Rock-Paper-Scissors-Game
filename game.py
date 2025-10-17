import random

# Rock, Paper, Scissors Game

print("=" * 50)
print("       ROCK, PAPER, SCISSORS GAME")
print("=" * 50)
print("Rules:")
print("• Rock beats Scissors")
print("• Scissors beats Paper")
print("• Paper beats Rock")
print("• Same choice = Tie!")
print()

# Game options
choices = ["rock", "paper", "scissors"]

while True:
    # Get user choice
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower().strip()
    
    # Validate user input
    if user_choice not in choices:
        print("❌ Invalid choice! Please enter rock, paper, or scissors.")
        print()
        continue
    
    # Computer makes random choice
    computer_choice = random.choice(choices)
    
    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    print("-" * 30)
    
    # Determine winner
    if user_choice == computer_choice:
        print("🤝 It's a TIE!")
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("🎉 You WIN! Rock crushes Scissors!")
        else:
            print("💻 Computer WINS! Paper covers Rock!")
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("🎉 You WIN! Paper covers Rock!")
        else:
            print("💻 Computer WINS! Scissors cut Paper!")
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("🎉 You WIN! Scissors cut Paper!")
        else:
            print("💻 Computer WINS! Rock crushes Scissors!")
    
    print()
    
    # Ask if user wants to play again
    play_again = input("Play again? (y/n): ").lower().strip()
    if play_again != 'y':
        print("Thanks for playing! 👋")
        break
    print("\n" + "=" * 30)
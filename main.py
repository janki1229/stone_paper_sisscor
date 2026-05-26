import random

def play_round(user_choice):
    """Handles the core logic for a single round of Stone-Paper-Scissors."""
    choices = ["stone", "paper", "scissors"]
    
    # Standardize input to lowercase
    user_choice = user_choice.lower().strip()
    
    # Check for invalid inputs
    if user_choice not in choices:
        return f"❌ Invalid input! Please choose from: {', '.join(choices)}."
        
    # Generate computer choice randomly
    comp_choice = random.choice(choices)
    print(f"🤖 Computer chose: {comp_choice.capitalize()}")
    
    # Determine the game result
    if user_choice == comp_choice:
        return "🤝 It's a Tie!"
        
    elif (user_choice == "stone" and comp_choice == "scissors") or \
         (user_choice == "paper" and comp_choice == "stone") or \
         (user_choice == "scissors" and comp_choice == "paper"):
        return "🎉 You Win this round!"
        
    else:
        return "😢 Computer Wins this round!"

# --- Main Menu-Driven Loop ---
while True:
    print("\n🎮 STONE-PAPER-SCISSORS GAME 🎮")
    print("1. Play a Round")
    print("2. Exit Game")
    
    choice = input("👉 Select an option (1-2): ").strip()
    
    if choice == "1":
        user_input = input("Enter your move (stone, paper, scissors): ")
        result = play_round(user_input)
        print(result)
        print("-" * 35)  # Visual separator for clean terminal output
        
    elif choice == "2":
        print("\n👋 Thanks for playing! Exiting...")
        break
        
    else:
        print("❌ Invalid Choice! Please enter 1 or 2.")
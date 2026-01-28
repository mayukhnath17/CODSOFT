"""
Task 4: Rock-Paper-Scissors Game
A classic game where the user plays against the computer.
"""

import random

class RockPaperScissors:
    def __init__(self):
        self.user_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.choices = ['rock', 'paper', 'scissors']
        self.choice_symbols = {
            'rock': '🪨',
            'paper': '📄',
            'scissors': '✂️'
        }
    
    def get_computer_choice(self):
        """Generate a random choice for the computer."""
        return random.choice(self.choices)
    
    def get_user_choice(self):
        """Get and validate user's choice."""
        while True:
            print("\nChoose your weapon:")
            print("1. Rock 🪨")
            print("2. Paper 📄")
            print("3. Scissors ✂️")
            
            choice = input("\nEnter your choice (1-3 or rock/paper/scissors): ").strip().lower()
            
            # Handle numeric input
            if choice == '1':
                return 'rock'
            elif choice == '2':
                return 'paper'
            elif choice == '3':
                return 'scissors'
            # Handle text input
            elif choice in self.choices:
                return choice
            else:
                print("✗ Invalid choice! Please enter 1, 2, 3, or rock/paper/scissors.")
    
    def determine_winner(self, user_choice, computer_choice):
        """
        Determine the winner of the round.
        Returns: 'user', 'computer', or 'tie'
        """
        if user_choice == computer_choice:
            return 'tie'
        
        winning_combinations = {
            'rock': 'scissors',      # Rock beats scissors
            'scissors': 'paper',     # Scissors beat paper
            'paper': 'rock'          # Paper beats rock
        }
        
        if winning_combinations[user_choice] == computer_choice:
            return 'user'
        else:
            return 'computer'
    
    def display_result(self, user_choice, computer_choice, winner):
        """Display the result of the round."""
        print("\n" + "="*60)
        print("ROUND RESULT")
        print("="*60)
        print(f"Your choice:     {user_choice.capitalize()} {self.choice_symbols[user_choice]}")
        print(f"Computer choice: {computer_choice.capitalize()} {self.choice_symbols[computer_choice]}")
        print("-"*60)
        
        if winner == 'tie':
            print("Result: It's a TIE! 🤝")
        elif winner == 'user':
            print("Result: You WIN! 🎉")
            self.user_score += 1
        else:
            print("Result: Computer WINS! 💻")
            self.computer_score += 1
        
        self.rounds_played += 1
        print("="*60)
    
    def display_score(self):
        """Display current score."""
        print("\n" + "="*60)
        print("SCOREBOARD")
        print("="*60)
        print(f"Rounds Played: {self.rounds_played}")
        print(f"Your Score:    {self.user_score}")
        print(f"Computer Score: {self.computer_score}")
        if self.rounds_played > 0:
            if self.user_score > self.computer_score:
                print("Status: You're in the LEAD! 🏆")
            elif self.computer_score > self.user_score:
                print("Status: Computer is in the LEAD! 🤖")
            else:
                print("Status: It's a TIE! 🤝")
        print("="*60)
    
    def play_round(self):
        """Play a single round of the game."""
        user_choice = self.get_user_choice()
        computer_choice = self.get_computer_choice()
        winner = self.determine_winner(user_choice, computer_choice)
        self.display_result(user_choice, computer_choice, winner)
        self.display_score()
    
    def play(self):
        """Main game loop."""
        print("="*60)
        print("ROCK-PAPER-SCISSORS GAME")
        print("="*60)
        print("\nGame Rules:")
        print("• Rock 🪨 beats Scissors ✂️")
        print("• Scissors ✂️ beat Paper 📄")
        print("• Paper 📄 beats Rock 🪨")
        print("• Same choice results in a tie!")
        
        while True:
            self.play_round()
            
            play_again = input("\nDo you want to play another round? (yes/no): ").strip().lower()
            if play_again not in ['yes', 'y']:
                break
        
        # Final summary
        print("\n" + "="*60)
        print("GAME SUMMARY")
        print("="*60)
        self.display_score()
        
        if self.user_score > self.computer_score:
            print("\n🎉 Congratulations! You won the game! 🎉")
        elif self.computer_score > self.user_score:
            print("\n🤖 Computer won the game. Better luck next time!")
        else:
            print("\n🤝 It's a tie! Great game!")
        
        print("\nThank you for playing Rock-Paper-Scissors!")
        print("="*60)

def main():
    game = RockPaperScissors()
    game.play()

if __name__ == "__main__":
    main()

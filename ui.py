"""
User interface for the 21-object Nim game.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

from typing import List
from player import Player


class ConsoleUI:
    """
    Console-based user interface for the 21-object Nim game.
    
    This class handles all display and input operations, keeping UI logic
    completely separated from game logic. It provides visual representation
    of the game state, manages user interactions, and displays game information.
    """
    
    def __init__(self):
        """Initialize the console UI."""
        pass
    
    def display_welcome(self):
        """
        Display the welcome message and game rules.
        
        Shows the game title, rules explanation, and sets up the visual
        context for the player.
        """
        print("\n" + "=" * 60)
        print("           Welcome to 21-OBJECT NIM GAME!")
        print("=" * 60)
        print("\nRules:")
        print("• Start with 21 objects")
        print("• Players take turns removing 1, 2, or 3 objects")
        print("• The player who takes the LAST object LOSES!")
        print("• Try to force your opponent to take the last object")
        print("\n" + "=" * 60)
    
    def display_state(self, remaining_objects: int, move_history: List[int] = None, pyramid_state=None):
        """
        Display the current game state with visual representation.
        
        Shows remaining objects using pyramid formation or | symbols and 
        optionally displays the move history if provided.
        
        Args:
            remaining_objects (int): Number of objects currently remaining
            move_history (List[int], optional): History of moves made so far
            pyramid_state: Optional pyramid structure for pyramid display
        """
        print("\n" + "-" * 50)
        print("CURRENT GAME STATE:")
        print("-" * 50)
        
        print(f"Objects remaining: {remaining_objects}")
        
        if pyramid_state is not None:
            # Display pyramid formation
            self.display_pyramid(pyramid_state)
        else:
            # Display objects visually using | symbols (fallback)
            if remaining_objects > 0:
                print("Visual representation:")
                full_rows = remaining_objects // 10
                remaining_in_partial = remaining_objects % 10
                
                # Display full rows of 10
                for i in range(full_rows):
                    print(f"Row {i+1}: | | | | | | | | | |")
                
                # Display partial row if any objects remain
                if remaining_in_partial > 0:
                    objects_display = "| " * remaining_in_partial
                    print(f"Row {full_rows + 1}: {objects_display}")
            else:
                print("No objects remaining - Game Over!")
        
        print("-" * 50)
        
        # Display move history if provided
        if move_history:
            self.display_move_history(move_history)
    
    def display_pyramid(self, pyramid_state):
        """
        Display the pyramid formation using 'O' characters.
        
        Args:
            pyramid_state: 2D list representing the pyramid state
        """
        print("Pyramid formation:")
        print()
        
        # Calculate spacing for centering
        max_width = len(pyramid_state[-1]) * 2 - 1  # Maximum width of bottom row
        
        for row_idx, row in enumerate(pyramid_state):
            # Create the row display
            row_display = ""
            for obj in row:
                if obj:  # Object exists
                    row_display += "O "
                else:  # Object removed
                    row_display += ". "
            
            # Remove trailing space
            row_display = row_display.rstrip()
            
            # Calculate spacing to center the row
            row_width = len(row_display)
            left_padding = (max_width - row_width) // 2
            
            # Display the row with proper centering
            print(" " * left_padding + row_display)
        
        print()
    
    def display_move_history(self, move_history: List[int]):
        """
        Display the history of moves made in the game.
        
        Args:
            move_history (List[int]): List of moves (number of objects removed each turn)
        """
        if not move_history:
            print("No moves made yet.")
            return
        
        print("\nMOVE HISTORY:")
        print("-" * 20)
        total_removed = 0
        for i, move in enumerate(move_history):
            total_removed += move
            player_num = (i % 2) + 1
            print(f"Move {i+1}: Player {player_num} removed {move} object(s) "
                  f"(Total removed: {total_removed})")
        print("-" * 20)
    
    def display_current_turn(self, player: Player):
        """
        Display whose turn it is to play.
        
        Args:
            player (Player): The player whose turn it is
        """
        print(f"\n>>> {player.name}'s Turn <<<")
    
    def display_winner(self, winner: Player):
        """
        Display the winner of the game with celebration.
        
        Args:
            winner (Player): The player who won the game
        """
        print("\n" + "=" * 60)
        print("                   GAME OVER!")
        print("=" * 60)
        print(f"🎉 CONGRATULATIONS {winner.name.upper()}! 🎉")
        print("            YOU ARE THE WINNER!")
        print("\nYour opponent took the last object and lost!")
        print("=" * 60)
    
    def display_error(self, error_message: str):
        """
        Display an error message to the user.
        
        Args:
            error_message (str): The error message to display
        """
        print(f"\n❌ ERROR: {error_message}")
        print("Please try again.\n")
    
    def get_player_input(self, prompt: str) -> str:
        """
        Get input from the user with a custom prompt.
        
        Args:
            prompt (str): The prompt message to display
            
        Returns:
            str: The user's input as a string
        """
        try:
            return input(f"{prompt}: ").strip()
        except KeyboardInterrupt:
            print("\n\nGame interrupted by user. Goodbye!")
            raise
        except EOFError:
            print("\n\nEnd of input reached. Goodbye!")
            raise
    
    def get_player_setup(self) -> List[Player]:
        """
        Get player setup from user input.
        
        Returns:
            List[Player]: List of configured players for the game
        """
        from player import HumanPlayer, ComputerPlayer
        
        print("\nPLAYER SETUP:")
        print("1. Human vs Human")
        print("2. Human vs Computer")
        print("3. Computer vs Computer")
        
        while True:
            try:
                choice = self.get_player_input("Choose game mode (1-3)")
                choice_num = int(choice)
                
                if choice_num == 1:
                    name1 = self.get_player_input("Enter name for Player 1") or "Player 1"
                    name2 = self.get_player_input("Enter name for Player 2") or "Player 2"
                    return [HumanPlayer(name1), HumanPlayer(name2)]
                
                elif choice_num == 2:
                    name = self.get_player_input("Enter your name") or "Human"
                    return [HumanPlayer(name), ComputerPlayer("Computer")]
                
                elif choice_num == 3:
                    return [ComputerPlayer("Computer 1"), ComputerPlayer("Computer 2")]
                
                else:
                    self.display_error("Please enter 1, 2, or 3")
                    
            except ValueError:
                self.display_error("Please enter a valid number")
            except (KeyboardInterrupt, EOFError):
                raise
    
    def ask_play_again(self) -> bool:
        """
        Ask the user if they want to play another game.
        
        Returns:
            bool: True if user wants to play again, False otherwise
        """
        while True:
            try:
                answer = self.get_player_input("Would you like to play again? (y/n)").lower()
                if answer in ['y', 'yes']:
                    return True
                elif answer in ['n', 'no']:
                    return False
                else:
                    self.display_error("Please enter 'y' for yes or 'n' for no")
            except (KeyboardInterrupt, EOFError):
                return False
    
    def display_goodbye(self):
        """Display farewell message when the game ends."""
        print("\n" + "=" * 50)
        print("        Thanks for playing 21-Object Nim!")
        print("               See you next time!")
        print("=" * 50)
        print("👋 Goodbye! 👋\n")
    
    def display_move_made(self, player: Player, objects_removed: int, remaining: int):
        """
        Display information about a move that was just made.
        
        Args:
            player (Player): The player who made the move
            objects_removed (int): Number of objects removed
            remaining (int): Number of objects remaining after the move
        """
        print(f"\n{player.name} removed {objects_removed} object(s).")
        print(f"Objects remaining: {remaining}")
    
    def pause_for_effect(self, seconds: float = 1.0):
        """
        Pause execution for dramatic effect (mainly for computer moves).
        
        Args:
            seconds (float): Number of seconds to pause
        """
        import time
        time.sleep(seconds)
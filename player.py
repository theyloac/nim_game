"""
Player classes for the 21-object Nim game.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

from abc import ABC, abstractmethod
from typing import List
import random


class Player(ABC):
    """
    Abstract base class for all player types in the Nim game.
    
    This class defines the interface that all player implementations must follow.
    Each player has a name and must implement the get_move method to determine
    how many objects to remove on their turn.
    
    Attributes:
        name (str): The player's name for identification and display purposes
    """
    
    def __init__(self, name: str):
        """
        Initialize a player with a name.
        
        Args:
            name (str): The player's name for identification and display
            
        Attributes initialized:
            name (str): Stores the player's name for game display and identification
        """
        self.name = name
    
    @abstractmethod
    def get_move(self, remaining_objects: int, valid_moves: List[int]) -> int:
        """
        Abstract method to get the player's move.
        
        This method must be implemented by all subclasses to define how
        the player chooses how many objects to remove.
        
        Args:
            remaining_objects (int): Current number of objects in the game
            valid_moves (List[int]): List of valid moves (typically [1, 2, 3]
                                   or fewer if less than 3 objects remain)
        
        Returns:
            int: Number of objects to remove (must be in valid_moves)
        """
        pass
    
    def __str__(self) -> str:
        """
        String representation of the player.
        
        Returns:
            str: The player's name
        """
        return self.name


class HumanPlayer(Player):
    """
    Human player that gets moves through console input.
    
    This class handles user interaction through the console, prompting
    for input and validating that the chosen move is valid.
    """
    
    def get_move(self, remaining_objects: int, valid_moves: List[int]) -> int:
        """
        Get a move from the human player via console input.
        
        Prompts the user to enter how many objects to remove, validates
        the input, and returns the chosen move. Continues prompting until
        a valid move is entered.
        
        Args:
            remaining_objects (int): Current number of objects in the game
            valid_moves (List[int]): List of valid moves that can be made
        
        Returns:
            int: Number of objects the player chose to remove
        """
        print(f"\n{self.name}'s turn!")
        print(f"Objects remaining: {remaining_objects}")
        print(f"You can remove: {', '.join(map(str, valid_moves))} objects")
        
        while True:
            try:
                # Get user input
                user_input = input(f"{self.name}, how many objects do you want to remove? ").strip()
                
                # Handle empty input
                if not user_input:
                    print("Please enter a number.")
                    continue
                
                # Convert to integer
                try:
                    move = int(user_input)
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                
                # Validate the move
                if move not in valid_moves:
                    if move < 1:
                        print("You must remove at least 1 object.")
                    elif move > 3:
                        print("You can remove at most 3 objects.")
                    elif move > remaining_objects:
                        print(f"You can't remove {move} objects. Only {remaining_objects} remain.")
                    else:
                        print(f"Invalid move. You can remove: {', '.join(map(str, valid_moves))} objects")
                    continue
                
                return move
                
            except KeyboardInterrupt:
                print("\nGame interrupted by user.")
                raise
            except EOFError:
                print("\nEnd of input reached.")
                raise
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                print("Please try again.")


class ComputerPlayer(Player):
    """
    Computer player that makes moves using a simple random strategy.
    
    This player randomly selects from the available valid moves,
    choosing to remove 1, 2, or 3 objects with equal probability.
    """
    
    def __init__(self, name: str = "Computer"):
        """
        Initialize a computer player.
        
        Args:
            name (str): The computer player's name (defaults to "Computer")
        """
        super().__init__(name)
    
    def get_move(self, remaining_objects: int, valid_moves: List[int]) -> int:
        """
        Get a random move from the computer player.
        
        Randomly selects one of the valid moves available. This provides
        unpredictable but fair gameplay against human players.
        
        Args:
            remaining_objects (int): Current number of objects in the game
            valid_moves (List[int]): List of valid moves that can be made
        
        Returns:
            int: Number of objects the computer chose to remove (random choice)
        """
        # Make a random choice from valid moves
        move = random.choice(valid_moves)
        
        print(f"\n{self.name}'s turn!")
        print(f"Objects remaining: {remaining_objects}")
        print(f"{self.name} removes {move} object(s).")
        
        return move
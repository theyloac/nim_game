"""
Game state management for Nim game.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

from typing import List, Tuple


class InvalidMoveError(Exception):
    """
    Custom exception raised when an invalid move is attempted in the game.
    
    This exception is raised when:
    - Attempting to remove 0 objects
    - Attempting to remove more than 3 objects
    - Attempting to remove more objects than are available
    - Game is already over
    """
    pass


class GameState:
    """
    Manages the state of a Nim game with 21 objects in pyramid formation.
    
    The 21 objects are arranged in a pyramid with 6 rows:
    Row 1: 1 object
    Row 2: 2 objects  
    Row 3: 3 objects
    Row 4: 4 objects
    Row 5: 5 objects
    Row 6: 6 objects (bottom row)
    Total: 1+2+3+4+5+6 = 21 objects
    
    Objects are removed from bottom-right to top-left.
    
    Attributes:
        pyramid (List[List[bool]]): 2D list representing the pyramid structure,
                                   where True = object exists, False = object removed
        move_history (List[int]): List tracking how many objects were removed
                                 in each move (chronological order)
    """
    
    def __init__(self):
        """
        Initialize the game state with 21 objects in pyramid formation.
        
        Creates a 6-row pyramid where each row i has i objects.
        Objects are tracked as a 2D structure for visualization.
        
        Attributes initialized:
            pyramid (List[List[bool]]): 2D pyramid structure with 6 rows,
                                       each containing True values for existing objects
            move_history (List[int]): Empty list to track move history
        """
        self.pyramid = [
            [True],                    # Row 1: 1 object
            [True, True],              # Row 2: 2 objects
            [True, True, True],        # Row 3: 3 objects
            [True, True, True, True],  # Row 4: 4 objects
            [True, True, True, True, True],     # Row 5: 5 objects
            [True, True, True, True, True, True] # Row 6: 6 objects
        ]
        self.move_history = []
    
    def remove_objects(self, count: int) -> None:
        """
        Remove a specified number of objects from the pyramid.
        
        Objects are removed from bottom-right to top-left, moving through
        the pyramid in reverse order (Row 6 right to left, then Row 5, etc.).
        
        Args:
            count (int): Number of objects to remove (must be 1, 2, or 3)
            
        Raises:
            InvalidMoveError: If the move is invalid (not 1-3 objects, 
                             more objects than available, or game is over)
        """
        # Check if game is already over
        if self.is_game_over():
            raise InvalidMoveError("Cannot make a move when the game is already over")
        
        # Validate count is between 1 and 3
        if count < 1 or count > 3:
            raise InvalidMoveError("You must remove between 1 and 3 objects")
        
        # Check if enough objects are available
        remaining = self.get_remaining_objects_count()
        if count > remaining:
            raise InvalidMoveError(f"Cannot remove {count} objects. Only {remaining} remaining")
        
        # Record the move in history
        self.move_history.append(count)
        
        # Remove objects from pyramid (bottom-right to top-left)
        objects_to_remove = count
        
        # Start from bottom row (row 5, index 5) and work up
        for row_idx in range(len(self.pyramid) - 1, -1, -1):
            if objects_to_remove == 0:
                break
            
            # Remove from right to left in current row
            for col_idx in range(len(self.pyramid[row_idx]) - 1, -1, -1):
                if objects_to_remove == 0:
                    break
                
                if self.pyramid[row_idx][col_idx]:  # Object exists
                    self.pyramid[row_idx][col_idx] = False  # Remove it
                    objects_to_remove -= 1
    
    def is_game_over(self) -> bool:
        """
        Check if the game is over.
        
        Returns:
            bool: True if no objects remain (game is over), False otherwise
        """
        return self.get_remaining_objects_count() == 0
    
    def get_remaining_objects_count(self) -> int:
        """
        Get the current number of objects remaining in the pyramid.
        
        Returns:
            int: Number of objects still available to be removed
        """
        count = 0
        for row in self.pyramid:
            for obj in row:
                if obj:  # Object still exists (True)
                    count += 1
        return count
    
    def get_move_history(self) -> List[int]:
        """
        Get the complete history of moves made in the game.
        
        Returns:
            List[int]: List of integers representing how many objects
                      were removed in each move (in chronological order)
        """
        return self.move_history.copy()
    
    def get_move_count(self) -> int:
        """
        Get the total number of moves made so far.
        
        Returns:
            int: Number of moves that have been made in the game
        """
        return len(self.move_history)
    
    def reset(self) -> None:
        """
        Reset the pyramid to its initial state.
        
        Restores the pyramid to 21 objects and clears the move history.
        """
        self.pyramid = [
            [True],                    # Row 1: 1 object
            [True, True],              # Row 2: 2 objects
            [True, True, True],        # Row 3: 3 objects
            [True, True, True, True],  # Row 4: 4 objects
            [True, True, True, True, True],     # Row 5: 5 objects
            [True, True, True, True, True, True] # Row 6: 6 objects
        ]
        self.move_history = []
    
    def get_valid_moves(self) -> List[int]:
        """
        Get a list of valid moves that can be made in the current state.
        
        Returns:
            List[int]: List of valid object counts that can be removed
                      (will be empty if game is over)
        """
        if self.is_game_over():
            return []
        
        remaining = self.get_remaining_objects_count()
        valid_moves = []
        for i in range(1, min(4, remaining + 1)):
            valid_moves.append(i)
        return valid_moves
    
    def get_pyramid(self) -> List[List[bool]]:
        """
        Get the current pyramid state.
        
        Returns:
            List[List[bool]]: 2D list representing the pyramid, where
                             True = object exists, False = object removed
        """
        return [row.copy() for row in self.pyramid]
    
    def __str__(self) -> str:
        """
        String representation of the current game state.
        
        Returns:
            str: Human-readable description of the current state
        """
        remaining = self.get_remaining_objects_count()
        return f"Objects remaining: {remaining}, Moves made: {len(self.move_history)}"
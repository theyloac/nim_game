"""
Main game controller for the 21-object Nim game.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

from typing import List
from game_state import GameState, InvalidMoveError
from player import Player, HumanPlayer, ComputerPlayer
from ui import ConsoleUI


class Game:
    """
    Main game controller for the 21-object Nim game.
    
    This class orchestrates the entire game flow, managing players, game state,
    and user interface. It handles the game loop, move validation, win conditions,
    and player interactions.
    
    Attributes:
        players (List[Player]): List of two players participating in the game
        ui (ConsoleUI): User interface for display and input operations
        game_state (GameState): Current state of the game (None until initialized)
        current_player_index (int): Index of the current player (0 or 1)
    
    Usage Example:
        # Create players and UI
        player1 = HumanPlayer("Alice")
        player2 = ComputerPlayer("Bob")
        ui = ConsoleUI()
        
        # Create and run the game
        game = Game(player1, player2, ui)
        game.play()
    
    The Game class follows the Model-View-Controller pattern:
    - Model: GameState (game data and rules)
    - View: ConsoleUI (display and input)
    - Controller: Game (orchestrates interactions)
    """
    
    def __init__(self, player1: Player, player2: Player, ui: ConsoleUI):
        """
        Initialize a new game with two players and a UI interface.
        
        Args:
            player1 (Player): The first player (goes first)
            player2 (Player): The second player
            ui (ConsoleUI): The user interface for display and input
        
        Attributes initialized:
            players (List[Player]): List containing both players [player1, player2]
            ui (ConsoleUI): Reference to the user interface instance
            game_state (GameState): Game state (None until game starts)
            current_player_index (int): Index of current player (starts at 0)
            
        Example:
            player1 = HumanPlayer("Human")
            player2 = ComputerPlayer("Computer")
            ui = ConsoleUI()
            game = Game(player1, player2, ui)
        """
        self.players = [player1, player2]
        self.ui = ui
        self.game_state = None
        self.current_player_index = 0
    
    def get_current_player(self) -> Player:
        """
        Get the player whose turn it is.
        
        Returns:
            Player: The current player
        """
        return self.players[self.current_player_index]
    
    def switch_player(self):
        """Switch to the next player's turn."""
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
    
    def get_winner(self) -> Player:
        """
        Determine the winner of the game.
        
        In 21-object Nim, the player who takes the last object loses,
        so the winner is the other player.
        
        Returns:
            Player: The winning player
            
        Raises:
            ValueError: If the game is not over yet
        """
        if not self.game_state.is_game_over():
            raise ValueError("Game is not over yet")
        
        # The player who just moved took the last object and loses
        # So the winner is the other player
        losing_player_index = (self.current_player_index - 1) % len(self.players)
        winner_index = (losing_player_index + 1) % len(self.players)
        return self.players[winner_index]
    
    def make_move(self, objects_to_remove: int) -> bool:
        """
        Attempt to make a move by removing objects.
        
        Args:
            objects_to_remove (int): Number of objects to remove (1-3)
            
        Returns:
            bool: True if move was successful, False if invalid
        """
        try:
            self.game_state.remove_objects(objects_to_remove)
            self.switch_player()
            return True
        except InvalidMoveError as e:
            self.ui.display_error(str(e))
            return False
    
    def play_single_game(self) -> Player:
        """
        Play a single game from start to finish.
        
        Returns:
            Player: The winner of the game
        """
        # Initialize game state
        self.game_state = GameState()
        self.current_player_index = 0
        
        # Main game loop
        while not self.game_state.is_game_over():
            current_player = self.get_current_player()
            
            # Display current game state with pyramid
            self.ui.display_state(
                self.game_state.get_remaining_objects_count(),
                self.game_state.get_move_history(),
                self.game_state.get_pyramid()
            )
            
            # Show whose turn it is
            self.ui.display_current_turn(current_player)
            
            # Get valid moves
            valid_moves = self.game_state.get_valid_moves()
            
            # Keep trying until a valid move is made
            move_made = False
            while not move_made:
                try:
                    # Get move from player
                    if isinstance(current_player, HumanPlayer):
                        # Human player handles their own input validation
                        move = current_player.get_move(
                            self.game_state.get_remaining_objects_count(),
                            valid_moves
                        )
                    else:
                        # Computer player
                        move = current_player.get_move(
                            self.game_state.get_remaining_objects_count(),
                            valid_moves
                        )
                        # Add pause for dramatic effect
                        self.ui.pause_for_effect(1.5)
                    
                    # Attempt to make the move
                    if self.make_move(move):
                        move_made = True
                        # Display the move that was made
                        remaining = self.game_state.get_remaining_objects_count()
                        self.ui.display_move_made(current_player, move, remaining)
                    # If move fails, loop will continue and re-prompt
                    
                except InvalidMoveError as e:
                    self.ui.display_error(str(e))
                    # Continue loop to re-prompt
                except (KeyboardInterrupt, EOFError):
                    self.ui.display_goodbye()
                    raise
                except Exception as e:
                    self.ui.display_error(f"Unexpected error: {e}")
                    # Continue loop to re-prompt
        
        # Game is over, determine winner
        winner = self.get_winner()
        
        # Display final game state with pyramid
        self.ui.display_state(
            self.game_state.get_remaining_objects_count(),
            self.game_state.get_move_history(),
            self.game_state.get_pyramid()
        )
        
        # Announce winner
        self.ui.display_winner(winner)
        
        return winner
    
    def play(self):
        """
        Run the complete game experience with play-again functionality.
        
        This is the main entry point for starting a game session.
        Handles welcome message, multiple games, and farewell.
        
        Example:
            game = Game(player1, player2, ui)
            game.play()  # Runs until player chooses not to play again
        """
        # Display welcome message
        self.ui.display_welcome()
        
        games_played = 0
        player1_wins = 0
        player2_wins = 0
        
        try:
            # Main game session loop
            while True:
                # Play a single game
                winner = self.play_single_game()
                games_played += 1
                
                # Track wins
                if winner == self.players[0]:
                    player1_wins += 1
                else:
                    player2_wins += 1
                
                # Display session statistics if multiple games played
                if games_played > 1:
                    print(f"\n--- SESSION STATISTICS ---")
                    print(f"Games played: {games_played}")
                    print(f"{self.players[0].name}: {player1_wins} wins")
                    print(f"{self.players[1].name}: {player2_wins} wins")
                    print("-" * 25)
                
                # Ask if they want to play again
                if not self.ui.ask_play_again():
                    break
                
                print("\n" + "="*50)
                print("           STARTING NEW GAME")
                print("="*50)
        
        except (KeyboardInterrupt, EOFError):
            # Handle user interruption gracefully
            pass
        
        # Display final statistics if multiple games were played
        if games_played > 1:
            print(f"\n=== FINAL SESSION STATISTICS ===")
            print(f"Total games played: {games_played}")
            print(f"{self.players[0].name}: {player1_wins} wins ({player1_wins/games_played*100:.1f}%)")
            print(f"{self.players[1].name}: {player2_wins} wins ({player2_wins/games_played*100:.1f}%)")
            print("=" * 35)
        
        # Display farewell
        self.ui.display_goodbye()


def create_game_from_ui() -> Game:
    """
    Factory function to create a game by getting player setup from UI.
    
    Returns:
        Game: A configured game ready to play
        
    Example:
        game = create_game_from_ui()
        game.play()
    """
    ui = ConsoleUI()
    ui.display_welcome()
    
    players = ui.get_player_setup()
    if len(players) != 2:
        raise ValueError("Exactly 2 players are required")
    
    return Game(players[0], players[1], ui)
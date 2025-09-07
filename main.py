"""
Main entry point for the 21-Object Nim Game.

This module provides the main entry point and menu system for the game,
handling user interaction, game mode selection, and overall application flow.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

import sys
from typing import List, Tuple
from game import Game
from player import Player, HumanPlayer, ComputerPlayer
from ui import ConsoleUI


class GameApp:
    """
    Main application class for the 21-Object Nim Game.
    
    Handles the menu system, game setup, and overall application flow.
    Provides a clean interface for users to select game modes and play.
    
    Attributes:
        ui (ConsoleUI): The user interface instance for handling display and input
    """
    
    def __init__(self):
        """
        Initialize the game application.
        
        Creates the ConsoleUI instance for handling all user interface operations.
        
        Attributes initialized:
            ui (ConsoleUI): Console user interface for menu display and user input
        """
        self.ui = ConsoleUI()
    
    def display_banner(self):
        """Display ASCII art welcome banner."""
        banner = """
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║    ██████╗  ██╗      ██████╗ ██████╗      ██╗███████╗ ██████╗████████╗      ║
║    ╚════██╗███║     ██╔═══██╗██╔══██╗     ██║██╔════╝██╔════╝╚══██╔══╝      ║
║     █████╔╝╚██║     ██║   ██║██████╔╝     ██║█████╗  ██║        ██║         ║
║    ██╔═══╝  ██║     ██║   ██║██╔══██╗██   ██║██╔══╝  ██║        ██║         ║
║    ███████╗ ██║     ╚██████╔╝██████╔╝╚█████╔╝███████╗╚██████╗   ██║         ║
║    ╚══════╝ ╚═╝      ╚═════╝ ╚═════╝  ╚════╝ ╚══════╝ ╚═════╝   ╚═╝         ║
║                                                                              ║
║                          ███╗   ██╗██╗███╗   ███╗                           ║
║                          ████╗  ██║██║████╗ ████║                           ║
║                          ██╔██╗ ██║██║██╔████╔██║                           ║
║                          ██║╚██╗██║██║██║╚██╔╝██║                           ║
║                          ██║ ╚████║██║██║ ╚═╝ ██║                           ║
║                          ╚═╝  ╚═══╝╚═╝╚═╝     ╚═╝                           ║
║                                                                              ║
║                    🎯 THE ULTIMATE STRATEGY CHALLENGE 🎯                     ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
        print(banner)
        print("\n" + "="*80)
        print("                        WELCOME TO 21-OBJECT NIM!")
        print("="*80)
        print()
        print("🎮 Game Rules:")
        print("   • Start with 21 objects")
        print("   • Players take turns removing 1, 2, or 3 objects")
        print("   • The player who takes the LAST object LOSES!")
        print("   • Use strategy to force your opponent into the losing position")
        print()
        print("🏆 Victory Condition:")
        print("   • Avoid taking the last object!")
        print("   • Force your opponent to take it instead!")
        print()
        print("="*80)
    
    def display_main_menu(self):
        """Display the main menu options."""
        print("\n" + "="*60)
        print("                      MAIN MENU")
        print("="*60)
        print()
        print("  🎯 Game Modes:")
        print("     1. Human vs Human      (Two players)")
        print("     2. Human vs Computer   (You vs AI)")
        print("     3. Computer vs Computer (Watch AI battle)")
        print()
        print("  ⚙️  Options:")
        print("     4. How to Play")
        print("     5. About the Game")
        print("     0. Exit Game")
        print()
        print("="*60)
    
    def get_menu_choice(self) -> int:
        """
        Get user's menu choice with validation.
        
        Returns:
            int: Valid menu choice (0-5)
        """
        while True:
            try:
                choice = input("Enter your choice (0-5): ").strip()
                
                if not choice:
                    self.ui.display_error("Please enter a choice")
                    continue
                
                choice_num = int(choice)
                
                if 0 <= choice_num <= 5:
                    return choice_num
                else:
                    self.ui.display_error("Please enter a number between 0 and 5")
                    
            except ValueError:
                self.ui.display_error("Please enter a valid number")
            except (KeyboardInterrupt, EOFError):
                print("\n\nExiting game. Goodbye!")
                sys.exit(0)
            except Exception as e:
                self.ui.display_error(f"Unexpected error: {e}")
    
    def setup_human_vs_human(self) -> Tuple[Player, Player]:
        """
        Set up Human vs Human game mode.
        
        Returns:
            Tuple[Player, Player]: Two human players
        """
        print("\n🎮 HUMAN vs HUMAN MODE")
        print("="*40)
        
        try:
            name1 = input("Enter name for Player 1: ").strip() or "Player 1"
            name2 = input("Enter name for Player 2: ").strip() or "Player 2"
            
            print(f"\n✅ Game setup complete!")
            print(f"   Player 1: {name1}")
            print(f"   Player 2: {name2}")
            print(f"   {name1} goes first!")
            
            return HumanPlayer(name1), HumanPlayer(name2)
            
        except (KeyboardInterrupt, EOFError):
            raise
        except Exception as e:
            self.ui.display_error(f"Error setting up players: {e}")
            return self.setup_human_vs_human()  # Retry
    
    def setup_human_vs_computer(self) -> Tuple[Player, Player]:
        """
        Set up Human vs Computer game mode.
        
        Returns:
            Tuple[Player, Player]: Human player and computer player
        """
        print("\n🤖 HUMAN vs COMPUTER MODE")
        print("="*40)
        
        try:
            name = input("Enter your name: ").strip() or "Human"
            
            print(f"\n✅ Game setup complete!")
            print(f"   Player: {name}")
            print(f"   Computer: AI Opponent")
            print(f"   {name} goes first!")
            
            return HumanPlayer(name), ComputerPlayer("Computer")
            
        except (KeyboardInterrupt, EOFError):
            raise
        except Exception as e:
            self.ui.display_error(f"Error setting up players: {e}")
            return self.setup_human_vs_computer()  # Retry
    
    def setup_computer_vs_computer(self) -> Tuple[Player, Player]:
        """
        Set up Computer vs Computer game mode.
        
        Returns:
            Tuple[Player, Player]: Two computer players
        """
        print("\n🤖 COMPUTER vs COMPUTER MODE")
        print("="*40)
        print("Watch two AI opponents battle it out!")
        print("Press Enter to continue or Ctrl+C to return to menu...")
        
        try:
            input()
            
            print(f"\n✅ Game setup complete!")
            print(f"   Computer 1: Random Strategy AI")
            print(f"   Computer 2: Random Strategy AI")
            print(f"   Computer 1 goes first!")
            
            return ComputerPlayer("Computer 1"), ComputerPlayer("Computer 2")
            
        except (KeyboardInterrupt, EOFError):
            raise
        except Exception as e:
            self.ui.display_error(f"Error setting up AI players: {e}")
            return self.setup_computer_vs_computer()  # Retry
    
    def display_how_to_play(self):
        """Display detailed game instructions."""
        print("\n" + "="*70)
        print("                        HOW TO PLAY")
        print("="*70)
        print()
        print("🎯 OBJECTIVE:")
        print("   • Avoid being the player who takes the last object!")
        print("   • Force your opponent to take the final object and lose!")
        print()
        print("📋 GAME SETUP:")
        print("   • The game starts with exactly 21 objects")
        print("   • Players alternate turns")
        print("   • First player is chosen during game setup")
        print()
        print("⚡ GAMEPLAY:")
        print("   • On your turn, you MUST remove 1, 2, or 3 objects")
        print("   • You cannot remove 0 objects or more than 3")
        print("   • You cannot remove more objects than remain")
        print("   • The game displays remaining objects visually")
        print()
        print("🏆 WINNING:")
        print("   • The player who takes the LAST object LOSES")
        print("   • The other player is declared the winner")
        print("   • Try to leave your opponent in a position where")
        print("     they must take the last object!")
        print()
        print("💡 STRATEGY TIPS:")
        print("   • Try to leave multiples of 4 objects for your opponent")
        print("   • If there are 5, 9, 13, 17, or 21 objects at the start")
        print("     of your turn, you're in a winning position!")
        print("   • Think ahead - what position will your move leave")
        print("     your opponent in?")
        print()
        print("="*70)
        input("Press Enter to return to main menu...")
    
    def display_about(self):
        """Display information about the game."""
        print("\n" + "="*70)
        print("                       ABOUT THIS GAME")
        print("="*70)
        print()
        print("🎮 GAME INFORMATION:")
        print("   • Name: 21-Object Nim")
        print("   • Type: Strategy/Mathematical Game")
        print("   • Players: 2 (Human vs Human, Human vs Computer)")
        print("   • Difficulty: Easy to learn, challenging to master")
        print()
        print("📚 BACKGROUND:")
        print("   • Nim is a classic mathematical strategy game")
        print("   • This variant uses 21 objects with 1-3 removal rule")
        print("   • The game has perfect mathematical strategy")
        print("   • Both players can see all information (perfect information)")
        print()
        print("🔢 MATHEMATICAL PROPERTIES:")
        print("   • This is a finite, deterministic game")
        print("   • There exists an optimal strategy for perfect play")
        print("   • The game always ends (no infinite loops possible)")
        print("   • Every position is either winning or losing")
        print()
        print("💻 TECHNICAL FEATURES:")
        print("   • Clean object-oriented Python implementation")
        print("   • Separation of game logic, UI, and player classes")
        print("   • Comprehensive error handling and input validation")
        print("   • Visual representation of game state")
        print()
        print("="*70)
        input("Press Enter to return to main menu...")
    
    def run_game_session(self, player1: Player, player2: Player):
        """
        Run a complete game session with the given players.
        
        Args:
            player1 (Player): First player
            player2 (Player): Second player
        """
        try:
            # Create and run the game
            game = Game(player1, player2, self.ui)
            game.play()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGame session interrupted. Returning to main menu...")
        except Exception as e:
            self.ui.display_error(f"An error occurred during the game: {e}")
            input("Press Enter to continue...")
    
    def run(self):
        """
        Main application loop.
        
        Displays menu, handles user choices, and manages game sessions.
        """
        try:
            # Display welcome banner
            self.display_banner()
            
            # Main application loop
            while True:
                self.display_main_menu()
                choice = self.get_menu_choice()
                
                if choice == 0:
                    # Exit game
                    print("\n" + "="*50)
                    print("     Thanks for playing 21-Object Nim!")
                    print("              See you next time!")
                    print("="*50)
                    print("👋 Goodbye! 👋")
                    break
                
                elif choice == 1:
                    # Human vs Human
                    try:
                        player1, player2 = self.setup_human_vs_human()
                        self.run_game_session(player1, player2)
                    except (KeyboardInterrupt, EOFError):
                        print("\nReturning to main menu...")
                        continue
                
                elif choice == 2:
                    # Human vs Computer
                    try:
                        player1, player2 = self.setup_human_vs_computer()
                        self.run_game_session(player1, player2)
                    except (KeyboardInterrupt, EOFError):
                        print("\nReturning to main menu...")
                        continue
                
                elif choice == 3:
                    # Computer vs Computer
                    try:
                        player1, player2 = self.setup_computer_vs_computer()
                        self.run_game_session(player1, player2)
                    except (KeyboardInterrupt, EOFError):
                        print("\nReturning to main menu...")
                        continue
                
                elif choice == 4:
                    # How to Play
                    self.display_how_to_play()
                
                elif choice == 5:
                    # About
                    self.display_about()
        
        except KeyboardInterrupt:
            print("\n\nApplication interrupted. Goodbye!")
        except Exception as e:
            print(f"\nUnexpected error occurred: {e}")
            print("The application will now exit.")
        
        finally:
            # Ensure clean exit
            sys.exit(0)


def main():
    """
    Main entry point for the 21-Object Nim Game.
    
    Creates and runs the main application instance.
    """
    app = GameApp()
    app.run()


if __name__ == "__main__":
    main()
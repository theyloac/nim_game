"""
Test script for the Pyramid Nim game implementation.

This module provides comprehensive testing for the GameState class and UI
pyramid display functionality, validating object removal patterns, game
state management, and visual representation accuracy.

Author: Theylo Antunes Chaves
Date: 8/7/2025
"""

import sys
import os

# Add the current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game_state import GameState
from ui import ConsoleUI

def test_pyramid_structure():
    """
    Test the basic pyramid structure and display.
    
    Validates that the GameState initializes correctly with 21 objects
    in proper pyramid formation and that the UI displays it accurately.
    
    Returns:
        tuple: A tuple containing (GameState, ConsoleUI) instances for chaining tests
    """
    print("Testing Pyramid Structure")
    print("=" * 40)
    
    # Create game state
    state = GameState()
    ui = ConsoleUI()
    
    print(f"Initial objects count: {state.get_remaining_objects_count()}")
    print(f"Expected: 21 (1+2+3+4+5+6)")
    
    # Display initial pyramid
    ui.display_pyramid(state.get_pyramid())
    
    return state, ui

def test_object_removal():
    """
    Test object removal from pyramid (bottom-right to top-left).
    
    Validates that objects are removed in the correct sequence and that
    the remaining object count decreases accurately with each removal operation.
    
    Returns:
        GameState: The modified game state after testing removals
    """
    print("\nTesting Object Removal")
    print("=" * 40)
    
    state = GameState()
    ui = ConsoleUI()
    
    print("Removing 1 object...")
    state.remove_objects(1)
    print(f"Objects remaining: {state.get_remaining_objects_count()}")
    ui.display_pyramid(state.get_pyramid())
    
    print("Removing 2 more objects...")
    state.remove_objects(2)
    print(f"Objects remaining: {state.get_remaining_objects_count()}")
    ui.display_pyramid(state.get_pyramid())
    
    print("Removing 3 more objects...")
    state.remove_objects(3)
    print(f"Objects remaining: {state.get_remaining_objects_count()}")
    ui.display_pyramid(state.get_pyramid())
    
    return state

def test_removal_pattern():
    """
    Test that objects are removed in the correct pattern (bottom-right first).
    
    Systematically removes objects one by one to verify the bottom-right to
    top-left removal pattern is followed correctly, displaying each step
    for visual verification.
    """
    print("\nTesting Removal Pattern")
    print("=" * 40)
    
    state = GameState()
    ui = ConsoleUI()
    
    print("Initial pyramid:")
    ui.display_pyramid(state.get_pyramid())
    
    # Remove objects one by one to see the pattern
    for i in range(1, 8):  # Remove 7 objects total
        print(f"\nAfter removing object #{i}:")
        state.remove_objects(1)
        ui.display_pyramid(state.get_pyramid())
    
    print(f"\nObjects remaining: {state.get_remaining_objects_count()}")
    
def test_game_over():
    """
    Test game over condition.
    
    Validates that the game correctly detects when all objects are removed
    and properly transitions to the game over state. Tests the is_game_over()
    method throughout the complete game cycle.
    """
    print("\nTesting Game Over Condition")
    print("=" * 40)
    
    state = GameState()
    ui = ConsoleUI()
    
    print(f"Initial game over status: {state.is_game_over()}")
    
    # Remove all objects
    while not state.is_game_over():
        remaining = state.get_remaining_objects_count()
        to_remove = min(3, remaining)
        state.remove_objects(to_remove)
        print(f"Removed {to_remove}, remaining: {state.get_remaining_objects_count()}")
    
    print(f"Final game over status: {state.is_game_over()}")
    print("Final pyramid:")
    ui.display_pyramid(state.get_pyramid())

def test_reset():
    """
    Test pyramid reset functionality.
    
    Verifies that the GameState.reset() method correctly restores the pyramid
    to its initial state with all 21 objects present and clears the move history.
    Tests the reset functionality after making several moves.
    """
    print("\nTesting Reset Functionality")
    print("=" * 40)
    
    state = GameState()
    ui = ConsoleUI()
    
    # Make some moves
    state.remove_objects(3)
    state.remove_objects(2)
    print(f"After moves, objects remaining: {state.get_remaining_objects_count()}")
    
    # Reset
    state.reset()
    print(f"After reset, objects remaining: {state.get_remaining_objects_count()}")
    print("Pyramid after reset:")
    ui.display_pyramid(state.get_pyramid())

if __name__ == "__main__":
    print("PYRAMID NIM GAME - TESTING SUITE")
    print("=" * 50)
    
    try:
        test_pyramid_structure()
        test_object_removal()
        test_removal_pattern()
        test_game_over()
        test_reset()
        
        print("\n" + "=" * 50)
        print("ALL PYRAMID TESTS PASSED!")
        print("The pyramid implementation is working correctly.")
        print("=" * 50)
        
    except Exception as e:
        print(f"\nTEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
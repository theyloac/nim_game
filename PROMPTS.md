# PROMPTS.md - Key Prompts for Nim Game Development with GenAI

## Purpose
This document outlines the key prompts used to develop a Nim game with Python using Claude and Claude Code Agent, based on the project requirements and pyramid display feature.

---

## Phase 1: Understanding and Learning

### Initial Game Explanation
```
Hello, I need to develop a Nim game software. I will be using python for that. 
Before we jump in the architecture and coding I want you explain to me about 
the Nim game, how works, rules (I never heard about nim game).
```

### Project Requirements Analysis
```
I have this task for a Nim game project. Can you help me understand the requirements 
and plan the architecture without providing code yet?

Requirements:
- Design, implement, test, and document a Nim game
- Start with 21 Nim: 2 players, 21 objects, take 1-3 objects per turn
- Use classes for decomposition
- Implement unit testing and exception handling
- Use proper docstring documentation
- Increase difficulty level with enhancements
```

---

## Phase 2: Architecture Design

### High-Level Design Instructions
```
I want you to give me instructions for Claude Code agent to build this Nim game. 
Instead of providing code directly, give me clear, structured instructions that 
I can give to the coding agent. Focus on class structure, separation of concerns, 
and best practices.
```

### Pyramid Display Feature
```
I would like to make the 21 objects in a pyramid architecture. The display should 
show 6 rows with 1, 2, 3, 4, 5, 6 objects respectively, totaling 21 objects.
```

---

## Phase 3: Claude Code Agent Instructions

### Project Setup
```
Create a Python project for a Nim game with the following structure:
- Create a main project folder called 'nim_game'
- Create files: game.py, player.py, game_state.py, ui.py, main.py, pyramid_test.py
- Create requirements.txt with pytest>=7.0.0
- Create a README.md file
- Set up virtual environment with venv
```

### Core GameState Implementation with Pyramid
```
In game_state.py, create a GameState class that:
- Stores the pyramid as 2D list with True/False values for each position
- Pyramid structure: [[True], [True, True], [True, True, True], [True, True, True, True], [True, True, True, True, True], [True, True, True, True, True, True]]
- Has a remove_objects() method with validation for 1-3 objects
- Removes objects from bottom-right to top-left pattern
- Tracks move history as list of integers
- Includes get_pyramid() method returning current state
- Raises InvalidMoveError for invalid moves
- Methods: is_game_over(), get_remaining_objects_count(), get_valid_moves(), reset()
- Include comprehensive docstrings with author name and date
```

### Pyramid UI Display
```
In ui.py, create a ConsoleUI class with pyramid display:
- Create display_pyramid() method showing pyramid visually
- Use 'O' for present objects, '.' for removed objects
- Center each row to create pyramid shape like:
         O
        O O
       O O O
      O O O O
     O O O O O
    O O O O O O
- Display methods: display_welcome(), display_state(), display_current_turn(), display_winner()
- Input methods: get_player_input(), get_player_setup(), ask_play_again()
- Error handling: display_error() with friendly messages
- Move tracking: display_move_made(), display_move_history()
- No color coding (simple console output)
- Include pause_for_effect() for computer moves
```

### Player Classes
```
In player.py, create:

1. Abstract Player base class:
   - Abstract get_move(remaining_objects, valid_moves) method
   - Player name attribute
   - __str__ method for display

2. HumanPlayer class:
   - Prompts for input (1-3 objects)
   - Input validation with re-prompting in get_move method
   - Clear error messages with specific feedback
   - Handles Ctrl+C and EOF gracefully

3. ComputerPlayer class:
   - Random strategy using random.choice(valid_moves)
   - Respects available objects limit
   - Announces moves with print statements
   - Simple random selection (no advanced AI)

Include comprehensive docstrings with author name and date
No SmartComputerPlayer or difficulty levels implemented
```

### Game Controller
```
In game.py, create a Game class that:
- Constructor accepts two Player objects and UI object
- play() method runs multiple games with play-again functionality
- play_single_game() method for individual game loop:
  - Display current pyramid state
  - Get current player's move
  - Validate and apply move using make_move()
  - Check win condition with is_game_over()
  - Switch players with switch_player()
  - Handle all exceptions gracefully
- get_winner() determines winner (other player, since last taker loses)
- Track session statistics (games played, wins per player)
- Methods: get_current_player(), make_move(), switch_player()
- Document with comprehensive docstrings and usage examples
```

### Main Entry Point
```
In main.py, create GameApp class with:
- ASCII art welcome banner with game rules
- Main menu system:
  1. Human vs Human
  2. Human vs Computer
  3. Computer vs Computer
  4. How to Play
  5. About the Game
  0. Exit
- Game mode setup functions: setup_human_vs_human(), setup_human_vs_computer(), setup_computer_vs_computer()
- Help sections: display_how_to_play(), display_about()
- run() method for main application loop
- run_game_session() to execute games
- Proper error handling for all inputs with get_menu_choice()
- No difficulty selection or separate statistics (handled in Game class)
```

---

## Phase 4: Testing

### Unit Testing
```
In pyramid_test.py, write comprehensive manual tests (not pytest):

Implemented tests:
- test_pyramid_structure() - validates initial 21-object pyramid
- test_object_removal() - tests removing 1, 2, 3 objects
- test_removal_pattern() - verifies bottom-right to top-left removal
- test_game_over() - checks game over detection
- test_reset() - validates pyramid reset functionality

Test format:
- Manual test execution with print statements
- Visual pyramid display verification
- Exception testing with try/catch
- Success/failure reporting
- No pytest framework used
- No fixtures or formal test runners
```

### Integration Testing
```
No separate integration testing file created.
Integration testing done through:
- Manual gameplay testing via main.py
- All three game modes (Human vs Human, Human vs Computer, Computer vs Computer)
- Complete game scenarios from start to finish
- Pyramid display verification at all states
- Error handling through actual gameplay
- Session statistics through multiple games
```

---

## Phase 5: Documentation and Final Touches

### Actual Implementation
```
The project focused on core functionality rather than visual enhancements:
- Clean console-based pyramid display with 'O' and '.' symbols
- Simple session statistics (win counts, percentages)
- No animations, colors, or advanced visual effects
- No game variations or configurable modes
- No file persistence or saved statistics
- Focus on solid architecture and code quality
```

---

## Phase 6: Documentation

### README Creation
```
Create a comprehensive README.md with:
# 21-Object Nim Game

## Description
- Game rules and objective (don't take the last object)
- Pyramid structure explanation (6 rows: 1+2+3+4+5+6=21)

## Installation
- Python 3.6+ requirements
- Simple setup instructions
- Virtual environment setup

## Usage
- How to start: python main.py
- Game modes: Human vs Human, Human vs Computer, Computer vs Computer
- Menu navigation and controls

## Architecture
- File structure overview
- Class relationships (MVC pattern)
- Design patterns used

## Features
- Pyramid visual display
- Three game modes
- Session statistics
- Error handling
- Play-again functionality

## Testing
- How to run pyramid_test.py
- Manual testing approach

## Documentation
- Link to documentation/ folder
- Simple explanations for all components
```

### Code Documentation
```
Implemented comprehensive docstrings:
- Module-level docstrings with author name and date
- Class docstrings with attribute descriptions
- Method docstrings with Args, Returns, and Raises sections
- Constructor docstrings describing instance attributes
- Consistent Google/NumPy style throughout
- No type hints used (not required for this project)
- Additional documentation files created:
  - game_state.md, game.md, main.md, player.md, ui.md, pyramid_test.md
  - All written in beginner-friendly language with analogies
```

---

## Error Handling and Code Quality

### Implemented Error Handling
```
Robust error handling implemented for:
- Non-integer input from users (handled in HumanPlayer)
- Out of range selections (< 1 or > 3) with specific error messages
- Taking more than available objects (InvalidMoveError)
- Keyboard interrupts (Ctrl+C) with graceful goodbye messages
- EOF handling for input termination
- User-friendly error messages throughout
- No logging to files (console-only feedback)
```

### Code Quality Achieved
```
High code quality standards maintained:
- Clean separation of concerns (MVC pattern)
- Abstract base classes for extensibility
- Comprehensive error handling
- Consistent code style throughout
- Professional docstring coverage
- Simple, readable algorithms
- No performance optimization needed (fast enough for console game)
```

---

## Tips for Effective Prompting

1. **Be Specific**: Include exact requirements, file names, and method names
2. **Request Quality**: Always ask for docstrings, type hints, and error handling
3. **Iterate**: Build core features first, then enhance incrementally
4. **Test Early**: Request tests immediately after each feature
5. **Visual Focus**: Emphasize the pyramid display in UI prompts
6. **Learn First**: Ask for explanations before implementation
7. **Review Code**: Request code review and optimization suggestions

---

## Sample Conversation Flow

1. Start with understanding the game
2. Discuss architecture without code
3. Give structured instructions to coding agent
4. Build core features (GameState, Player, UI)
5. Add game controller and main loop
6. Implement testing suite
7. Add enhancements (AI, variations)
8. Polish with visual improvements
9. Document everything
10. Optimize and refactor

---

*Generated for Nim Game Project - Software Development Course*
*Using Claude AI and Claude Code Agent for implementation*
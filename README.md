# 21-Object Nim Game

A fun strategy game built in Python where players try to avoid taking the last object!

## What is this game?

**21-Object Nim** is a classic strategy game where:
- You start with 21 objects arranged in a pyramid
- Players take turns removing 1, 2, or 3 objects
- **The player who takes the LAST object LOSES!**
- Try to force your opponent into taking the final object

## Game Features

🎮 **Three Game Modes:**
- Human vs Human (play with friends)
- Human vs Computer (practice against AI)
- Computer vs Computer (watch AI battle)

🏔️ **Visual Pyramid Display:**
- Objects shown as `O` (present) and `.` (removed)
- Beautiful pyramid formation
- Easy to see game progress

📊 **Game Statistics:**
- Track wins across multiple games
- Move history for each game
- Session statistics

🛡️ **User-Friendly:**
- Clear error messages
- Patient input validation
- Graceful interruption handling

## How to Run

### Requirements
- Python 3.6 or higher
- No external libraries needed!

### Quick Start
1. **Navigate to the game folder:**
   ```bash
   cd nim_game
   ```

2. **Run the main game:**
   ```bash
   python main.py
   ```

3. **Follow the menu:**
   - Choose your game mode (1, 2, or 3)
   - Enter player names when asked
   - Start playing!

### Running Tests
To make sure everything works correctly:
```bash
python pyramid_test.py
```

## Game Rules (Simple!)

1. **Start:** 21 objects in pyramid formation
2. **Your turn:** Remove 1, 2, or 3 objects
3. **Goal:** DON'T be the player who takes the last object
4. **Strategy:** Try to leave your opponent in a losing position

## What the pyramid looks like:

```
Initial state (21 objects):        After removing 3 objects:
    O                                  O
   O O                                O O
  O O O                              O O O
 O O O O                            O O O O
O O O O O                          O O O O O
O O O O O O                        O O O O . . .
```

## Project Structure

```
nim_game/
├── main.py           # Main application with menus
├── game.py           # Game controller and logic
├── game_state.py     # Pyramid state management
├── player.py         # Player types (Human/Computer)
├── ui.py             # User interface and display
├── pyramid_test.py   # Testing suite
├── requirements.txt  # Dependencies (just pytest)
├── README.md         # This file
└── documentation/    # Detailed documentation
    ├── main.md
    ├── game.md
    ├── game_state.md
    ├── player.md
    ├── ui.md
    └── pyramid_test.md
```

## Example Game Session

```
Enter your choice (0-5): 2

🤖 HUMAN vs COMPUTER MODE
Enter your name: Alice

✅ Game setup complete!
   Player: Alice
   Computer: AI Opponent
   Alice goes first!

Objects remaining: 21
    O
   O O
  O O O
 O O O O
O O O O O
O O O O O O

>>> Alice's Turn <<<
Alice, how many objects do you want to remove? 2

Alice removed 2 object(s).
Objects remaining: 19

>>> Computer's Turn <<<
Computer removes 1 object(s).
Objects remaining: 18

... game continues ...

🎉 CONGRATULATIONS ALICE! 🎉
YOU ARE THE WINNER!
```

## Strategy Tips

- Try to leave multiples of 4 objects for your opponent
- If you start your turn with 5, 9, 13, 17, or 21 objects, you're in a winning position
- Think ahead: what position will your move leave your opponent in?

## Troubleshooting

**Game won't start?**
- Make sure you're in the `nim_game` folder
- Check that Python is installed: `python --version`

**Tests failing?**
- Run `python pyramid_test.py` to see what's wrong
- Check that all files are present

**Having input issues?**
- The game handles Ctrl+C gracefully
- Type numbers only when asked for choices
- Press Enter after typing your input

## Author

**Theylo Antunes Chaves**  
Created: August 7, 2025

## Documentation

For detailed explanations of how each part works, check the `documentation/` folder:
- `main.md` - Application and menu system
- `game.md` - Game controller and flow
- `game_state.md` - Pyramid and state management
- `player.md` - Human and computer players
- `ui.md` - Display and user interface
- `pyramid_test.md` - Testing system

All documentation is written in simple, easy-to-understand language!

---

**Have fun playing!** 🎮 Remember: don't take the last object! 😄
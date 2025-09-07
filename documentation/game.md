# Game Controller Documentation

## What is game.py?

The `game.py` file is the **conductor** of our Nim game. Just like a conductor leads an orchestra, this file coordinates everything - the players, the game rules, the display, and makes sure the game flows smoothly from start to finish.

Think of it like a **game master** that runs the entire show!

## The Main Part: Game Class

The `Game` class is like the **director** of a play. It knows:
- Who the players are
- Whose turn it is  
- What's happening in the game
- When the game is over
- Who won

## What the Game Class Keeps Track Of

### The Game's Memory
- **players**: The two people (or computers) playing
- **ui**: The display system (what you see on screen)
- **game_state**: The current situation (how many objects left, etc.)
- **current_player_index**: Whose turn it is (0 for first player, 1 for second)

## How a Game Works (Step by Step)

### 1. Setting Up the Game
```
Game gets created with:
- Player 1 (could be human or computer)
- Player 2 (could be human or computer)  
- UI system (for showing things on screen)
```

### 2. Playing the Game
```
1. Show the pyramid and game info
2. Tell everyone whose turn it is
3. Ask the current player to make a move
4. Check if the move is legal
5. Update the pyramid (remove objects)
6. Switch to the other player
7. Repeat until game is over
```

### 3. Ending the Game
```
- When no objects are left, game is over
- The player who took the LAST object LOSES
- The other player WINS
- Show the winner and final statistics
```

## Main Things the Game Can Do

### 1. `get_current_player()`
**What it does:** Tells you whose turn it is
**Example:** Returns "Alice" or "Computer" - whoever's turn it is right now

### 2. `switch_player()`
**What it does:** Changes turns between players
**Example:** If it was Alice's turn, now it's Bob's turn

### 3. `make_move(objects_to_remove)`
**What it does:** Tries to remove objects from the pyramid
**Example:** `make_move(2)` tries to remove 2 objects
**Returns:** `True` if successful, `False` if illegal move

### 4. `get_winner()`
**What it does:** Figures out who won when game is over
**Important:** The person who took the LAST object LOSES!

### 5. `play_single_game()`
**What it does:** Runs one complete game from start to finish
**Returns:** The winner of that game

### 6. `play()`
**What it does:** The main game experience - can play multiple games
**Features:** 
- Welcome message
- Play again option
- Game statistics (how many games each player won)
- Farewell message

## Game Flow Example

```
🎮 GAME STARTS
┌─────────────────────┐
│ Welcome to Nim!     │
│ Alice vs Computer   │
└─────────────────────┘

📊 SHOW GAME STATE
┌─────────────────────┐
│ Objects: 21         │
│    O                │
│   O O               │
│  O O O              │
│ O O O O             │
│O O O O O            │
│O O O O O O          │
└─────────────────────┘

🎯 ALICE'S TURN
"Alice, remove 1-3 objects"
Alice chooses: 2

📊 UPDATE GAME STATE  
┌─────────────────────┐
│ Objects: 19         │
│    O                │
│   O O               │
│  O O O              │
│ O O O O             │
│O O O O O            │
│O O O O . .          │
└─────────────────────┘

🔄 SWITCH TO COMPUTER
"Computer's turn"
Computer chooses: 1

... continue until someone takes last object ...

🏆 GAME OVER
┌─────────────────────┐
│ Computer took the   │
│ last object!        │
│ ALICE WINS! 🎉      │
└─────────────────────┘

❓ PLAY AGAIN?
"Would you like to play again? (y/n)"
```

## The MVC Pattern (Simple Explanation)

The Game class follows a design pattern called **MVC** (Model-View-Controller):

- **Model** (GameState): Keeps track of the data (pyramid, moves)
- **View** (ConsoleUI): Shows things to the player (display, input)  
- **Controller** (Game): Coordinates everything and makes decisions

It's like a restaurant:
- **Model** = Kitchen (where food is prepared/stored)
- **View** = Waiter (interacts with customers)
- **Controller** = Manager (coordinates kitchen and waiter)

## Multiple Games Feature

The Game class is smart - it can run multiple games in a row:

```
Game 1: Alice wins
Game 2: Computer wins  
Game 3: Alice wins

Final Stats:
- Total games: 3
- Alice: 2 wins (66.7%)
- Computer: 1 win (33.3%)
```

## Error Handling

The Game class is **very careful** and handles problems gracefully:

- **Player interrupts game (Ctrl+C)**: Shows "goodbye" and exits cleanly
- **Invalid moves**: Shows error message and asks again  
- **Unexpected errors**: Shows error but keeps game running
- **End of input**: Handles gracefully without crashing

## Why This Matters

The Game class is the **heart** of the entire application. Without it:
- Players wouldn't take turns properly
- Moves wouldn't be validated
- Nobody would know when the game ends
- Statistics wouldn't be tracked
- The game would be chaos!

It's the **organizer** that makes sure everything happens in the right order and everyone has fun playing!

## Simple Analogy

Think of the Game class like a **sports referee**:
- Knows the rules ✓
- Keeps track of the score ✓  
- Makes sure players take turns ✓
- Decides when the game is over ✓
- Declares the winner ✓
- Handles disputes gracefully ✓

Just like a good referee makes a sports game run smoothly, the Game class makes our Nim game run perfectly!
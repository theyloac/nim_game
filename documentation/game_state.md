# Game State Documentation

## What is game_state.py?

The `game_state.py` file is the **brain** of our Nim game. It keeps track of everything that happens during the game - like how many objects are left, where they are, and what moves players have made.

Think of it like a **scorekeeper** that never forgets anything!

## The Two Main Parts

### 1. InvalidMoveError
This is like a "referee" that says "Hey, that's not allowed!" when someone tries to make an illegal move.

**When does it speak up?**
- When you try to remove 0 objects (you must take at least 1!)
- When you try to remove more than 3 objects (maximum is 3!)
- When you try to remove more objects than what's left
- When the game is already over

### 2. GameState Class
This is the main part that manages everything about the game.

## How the Pyramid Works

Imagine 21 objects arranged like this:
```
    O           <- Row 1: 1 object
   O O          <- Row 2: 2 objects  
  O O O         <- Row 3: 3 objects
 O O O O        <- Row 4: 4 objects
O O O O O       <- Row 5: 5 objects
O O O O O O     <- Row 6: 6 objects (bottom)
```

**Total:** 1+2+3+4+5+6 = 21 objects

## How Objects Are Removed

Objects are removed in a specific pattern: **bottom-right to top-left**

Think of it like taking books off a pyramid of books - you start from the bottom corner so it doesn't fall over!

**Removal order:**
1. Bottom row, rightmost object first
2. When bottom row is empty, move to next row up
3. Continue until all objects are gone

## What GameState Keeps Track Of

### The Pyramid Structure
- Uses `True` = object is there
- Uses `False` = object has been removed
- Stored as a list of lists (like a table)

### Move History
- Remembers every move: "Player removed 2 objects", "Player removed 1 object", etc.
- Keeps them in order so you can see the whole game story

## Main Things GameState Can Do

### 1. `remove_objects(count)`
**What it does:** Takes away objects from the pyramid
**Example:** `remove_objects(3)` removes 3 objects

### 2. `is_game_over()`
**What it does:** Checks if all objects are gone
**Returns:** `True` if game is over, `False` if still playing

### 3. `get_remaining_objects_count()`
**What it does:** Counts how many objects are still there
**Example:** Returns `18` if 3 objects have been removed

### 4. `get_move_history()`
**What it does:** Shows all the moves that happened
**Example:** `[2, 1, 3]` means first player took 2, second took 1, first took 3

### 5. `get_valid_moves()`
**What it does:** Shows what moves you can make right now
**Example:** `[1, 2, 3]` if 3+ objects remain, or `[1, 2]` if only 2 remain

### 6. `reset()`
**What it does:** Puts everything back to the beginning
**Result:** 21 objects back, no moves recorded

## Simple Example

```
Start: 21 objects in pyramid
Player 1 removes 2 objects → 19 left
Player 2 removes 1 object → 18 left  
Player 1 removes 3 objects → 15 left
...continue until someone takes the last object and loses!
```

## Why This Matters

The GameState is like the **memory** of the game. Without it:
- Players wouldn't know how many objects are left
- The game couldn't tell when someone wins
- Nobody would remember what moves were made
- The visual pyramid display wouldn't work

It's the foundation that makes everything else possible!

## Visual Representation

When objects are removed, the pyramid changes:
```
Before removing 1 object:     After removing 1 object:
    O                             O
   O O                           O O  
  O O O                         O O O
 O O O O                       O O O O
O O O O O                     O O O O O
O O O O O O                   O O O O O .
```
(The `.` shows where an object was removed)

This makes it easy to see the game progress and understand what's happening!
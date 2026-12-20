# Codebreaker Challenge

A text-based Python game where one player creates a secret code and the other
tries to crack it. The game supports human and machine players, configurable
code lengths and attempt limits, difficulty settings, hints, scoreboards, and
saved game settings.

## Requirements

- Python 3
- A terminal that supports basic text input/output

No third-party packages are required.

## Run the Game

From the project directory:

```bash
python codebreaker.py
```

On systems where Python is invoked with `python3`, use:

```bash
python3 codebreaker.py
```

## How to Play

The main menu provides these options:

1. **Setup Game** - Choose human or machine roles, code length, and maximum attempts.
2. **View Scoreboard** - Display recorded game results.
3. **Set Difficulty Level** - Choose Easy, Normal, or Hard.
4. **Start the Game** - Begin a round of Codebreaker.
5. **Quit** - Exit the game.

The secret code contains unique digits. Enter guesses with the same number of
unique digits as the configured code length. After each guess, the game reports:

- **Correct Pos** - Digits that are in the correct position.
- **Misplaced** - Digits that are in the code but in the wrong position.

The game ends when the code is cracked or all attempts are used.

## Configuration

The game creates `data/settings.txt` when it is first run. Settings are saved
between sessions and include:

- Player types (`human` or `machine`)
- Code length (1-10)
- Maximum attempts
- Difficulty (`Easy`, `Normal`, or `Hard`)

The current settings file is:

```text
player1_type=human
player2_type=machine
code_length=10
max_attempts=3
difficulty=Easy
```

## Data Files

The `data/` directory contains:

- `settings.txt` - Saved game configuration.
- `scoreboards.txt` - Recorded win/loss results.
- `game_records.txt` - Reserved for game record data.

## Project Structure

```text
codebreaker_assignment/
|-- codebreaker.py
|-- README.md
`-- data/
    |-- settings.txt
    |-- scoreboards.txt
    `-- game_records.txt
```

## Author

Olagunju Temitope Moses

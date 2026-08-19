# iLearn

iLearn is a computer science revision app built with Pygame, tailored to the **OCR A-Level Computer Science** specification. It brings together three interactive revision tools in one app: flashcards, a Little Man Computer (LMC) simulator, and a hand-drawn logic gate marker powered by a neural network built from scratch.

## Features

- **Main Menu** — simple hub with three options: Flashcards, LMC, and Logic Gates.
- **Flashcards**
  - Prewritten flashcards covering OCR A-Level CS topics
  - Rank flashcards as you revise to track how well you know them
  - Filter/select by topic
- **LMC (Little Man Computer)**
  - Simulates the LMC architecture
  - Built-in text editor to write and run your own LMC programs
- **Logic Gates**
  - Prompts you to draw a given logic gate
  - Marks your drawing using a neural network implemented from scratch with NumPy

## Requirements

- Python 3.x
- [Pygame](https://www.pygame.org/)
- NumPy
- Pillow (PIL)
- keyboard
- pyperclip

(`os` and `time` are part of the Python standard library and need no separate install.)

Install the dependencies with:

```bash
pip install pygame numpy pillow keyboard pyperclip
```

## Running the app

```bash
python main.py
```

## Usage

1. Launch the app to reach the **main menu**.
2. Choose one of three sections:
   - **Flashcards** — browse prewritten cards, select topics, and rank each card based on how confident you are.
   - **LMC** — write and run your own Little Man Computer programs in the built-in text editor.
   - **Logic Gates** — draw the logic gate you're asked for; the app marks your drawing using a NumPy neural network.

## Notes

- Designed specifically around the OCR A-Level Computer Science specification.
- The logic gate marking model is trained/implemented from scratch (no external ML libraries).

## License

_Add a license here if you'd like others to know how they can use/share this project (e.g. MIT)._

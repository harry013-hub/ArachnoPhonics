from functions import load_words, build_display, check_word, clear_screen, introduction
import random
import spiderDraw as sd
import time

# ─────────────────────────────────────────────────────────────
# ArachnoPhonics — main game loop
#
# Hangman-style word guessing game. Each wrong guess adds a
# body part to the spider (see spiderDraw.py — 7 stages total,
# 0 = empty web, 6 = full spider / game over).
#
#   L15  Pseudocode + setup   — load words, pick a secret, set up
#                               display word with underscores
#   L16  Letter-guessing      — prompt for guess, reveal letters,
#                               count wrong guesses, draw spider
#   L17  Win / Lose / Replay  — end states + play-again loop
# ─────────────────────────────────────────────────────────────

# TODO (L15, checklist step 1): import the tools main.py needs —
#   the random module, the spiderDraw module (alias it as sd),
#   and load_words + build_display from functions.


# TODO (L15, checklist step 2): SPIDER_STAGES — a list of the seven
#   spider functions from sd (sd.spider_0 … sd.spider_6) as
#   references, no parentheses. See the Core Concept example.
SPIDER_STAGES = [
    sd.spider_0, sd.spider_1, sd.spider_2, 
    sd.spider_3, sd.spider_4, sd.spider_5, sd.spider_6
]

MAX_WRONG = 6


def play_round():
  
  introduction(input("Your name: "))
  words = load_words("words.txt")
  secret = random.choice(words).upper()

  correct = []
  incorrect = []
  tries = 0
  game = True

  while game:
    clear_screen()
    print(SPIDER_STAGES[len(incorrect)]())
    
    
    progress = build_display(secret, correct)
    print(progress)
    tries = check_word(correct, incorrect, secret, tries)
    
    if "_" not in progress:
        print(f"You won! The word was {secret}.")
        game = False
    elif len(incorrect) >= MAX_WRONG:        # MAX_WRONG is the constant you set in L15 setup
        print(f"You lost. The word was {secret}.")
        game = False

    time.sleep(1)
    
    
    

    
def main():
    again = "y"
    while again.lower().startswith("y"):
        play_round()
        again = input("Play again? (y/n): ")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()

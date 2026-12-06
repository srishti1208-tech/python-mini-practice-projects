# Challenge: let the player ask for a hint
# The word bank below pairs each word with a hint. Wire up a "hint" option
# so a stuck player can reveal the clue and then keep guessing.

# 1. Pick a random pair from word_bank and unpack it into word and hint.
# 2. Update the guess prompt so the player knows "hint" is now an option.
# 3. If the player types "hint", show them the hint, then ask them to guess again.
#    * Hint: this will require adding a second input prompt!
#    * Hint: keep the "hint" check in its own separate if, above the
#      skip/correct/wrong block. Skip, correct, and wrong all end the turn,
#      but a hint doesn't. Keeping it separate lets the game show the hint
#      and then still check the guess the player types next.
# 4. Optional: Add a couple of your own word/hint pairs to the list.

import random

word_bank = [
    ("standup", "Every morning, our fifteen-minute ____ meeting lasts until lunch."),
    ("syntax", "One missing bracket, and Python hits me with a ____ error."),
    ("debug", "I spent four hours trying to ____ my code. Turns out I was missing comma."),
    ("deploy", "It's Friday at 5pm, definitely the best time to ____ new code."),
    ("bandwidth", "Sorry boss, I can't take on more work. I just don't have the ____."),
    ("meeting", "That ninety-minute ____ could have been an email."),
    ("deadline", "Of course we'll hit the ____, no problem! Well, within a couple of days. Maybe a week."),
    ("backup", "We finally made a ____ of everything, the day after the laptop died."),
    ("server", "I'm getting a 500 error, which means the ____ is down again."),
    ("prototype", "It's just an early ____, so please ignore that clicking anywhere crashes it."),
]

no_of_guess = 1
used_words = []
marks = 0
while no_of_guess <=5:
    #here the repeat happens
    word, hint = random.choice(word_bank)
    while (word,hint) in used_words:
        word, hint = random.choice(word_bank)
    used_words.append((word, hint))
    letters = list(word)
    random.shuffle(letters)
    
    scrambled_word = "".join(letters).upper()
    print(f"Round {no_of_guess}")
    print(f"Scrambled: {scrambled_word}")
    guess = input("Guess the word (or type 'hint'/skip' to get a hint or skip the chance)").strip().lower()

    if guess == "hint":
        print()
        print(f"hint: {hint}")
        print()
        guess = input("your guess (or 'skip'):").strip().lower()

    if guess == "quit":
        print("thanks for playing")
        break
    elif guess == "skip":
        print(f"Skipped! The word is: '{word}'.")
    elif guess == word:
        print(f"CORRECT!:{word}")
        marks+=1
        print(f"your score is{marks}")
    else:
        print(f"sorry wrong answer❌ correct is :'{word}'")
    no_of_guess+=1
print()
print(f"final score: {marks}/{5}")
print()
if marks == 5:
    print("INCREDIBLE!!! 🥳🤯....")
elif marks == 4:
    print("NEAR PERRRRFECTION!!!!😮‍💨😏....")
elif marks == 3:
    print("Not BAD 🫠😶....")
elif marks == 2:
    print("huhhh!!! that's lowww!!🥲....")
else:
    print("you failed!!😓.....")
  
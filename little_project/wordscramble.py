# import random
# words = ["aura" , "level", "life"]
# word = random.choice(words)
# print(word)

# print(word)

# letters = list(word)
# random.shuffle(letters)
# print(letters)
# scrambled_word = "".join(letters)

# print(f"Scrambled word is {scrambled_word}")

#1:24:28

import random
words = ["aura" , "level", "life"]
word = random.choice(words)




letters = list(word)
random.shuffle(letters)
# print(letters)
scrambled_word = "".join(letters).upper()

print(f"Scrambled word is {scrambled_word}")

guess = input("Guess the word (or type 'skip' to skip)").strip().lower()

if guess == "skip":
    print(f"Skipped! The word is: '{word}'.")
elif guess == word:
    print(f"CORRECT!:{word}")
else:
    print(f"sorry wrong answer❌ correct is :'{word}'")


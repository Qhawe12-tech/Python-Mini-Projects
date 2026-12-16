import random

TOTAL_ROUND = 5
words = ["standup", "syntax", "debug", "deploy", "bandwidth", "meeting", "deadline", "backup", "server", "prototype"]
already_existing = []
score = 0

rounds = 1
while rounds <= TOTAL_ROUND:
    print(f"This is round {rounds} of {TOTAL_ROUND}")
    option = input("Type quit to quit, or press Enter to continue: ")
    option = option.lower().strip()

    if option == "quit":
        break

    # Pick a word that has not been used yet
    chosen_word = random.choice(words)
    while chosen_word in already_existing:
        chosen_word = random.choice(words)
    already_existing.append(chosen_word)

    letters = list(chosen_word)
    random.shuffle(letters)
    result = "".join(letters)
    print("Scrambled word: " + result)

    hint = input("Would you like a hint? (yes/no): ")
    hint = hint.lower().strip()
    if hint == "yes":
        print("Hint: " + chosen_word[1])
    else:
        print("No hint will be provided. Good luck!")

    guess = input("Guess the word or type skip to skip the question: ")
    guess = guess.lower().strip()
    if guess == chosen_word:
        score += 1
        print("Congratulations, you guessed the correct word!")
    elif guess == "skip":
        print("You selected the skip option. The correct word was: " + chosen_word)
    else:
        print("Sorry, that was the incorrect guess. The correct word was: " + chosen_word)

    rounds += 1

print(f"Thanks for playing! Final score: {score}/{TOTAL_ROUND}")

if score == 5:
    print("Flawless! All tests passing, zero bugs.")
elif score == 4:
    print("Near perfect, only one failing test!")
elif score == 3:
    print("Good effort! The code runs, and that's what counts.")
else:
    print("Have you tried turning it off and on again?")
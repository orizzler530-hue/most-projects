# trivia game!

import random

questions_by_mode = {
    "easy": [
        ("What is 2 + 3? ", "5"),
        ("Which animal says meow? ", "cat"),
        ("How many days are in a week? ", "7"),
        ("What color do red and yellow make? ", "orange"),
        ("What is the capital of France? ", "paris"),
    ],
    "normal": [
        ("What is the largest ocean on Earth? ", "pacific"),
        ("Which planet is known as the Red Planet? ", "mars"),
        ("How many sides does a hexagon have? ", "6"),
        ("What is the chemical symbol for water? ", "h2o"),
        ("Which country is famous for the Great Wall? ", "china"),
    ],
    "medium": [
        ("What is the square root of 144? ", "12"),
        ("Who wrote 'Romeo and Juliet'? ", "william shakespeare"),
        ("What is the largest desert in the world? ", "antarctic desert"),
        ("What is the name of the process plants use to make food from sunlight? ", "photosynthesis"),
        ("Which element has the chemical symbol Fe? ", "iron"),
    ],
    "hard": [
        ("What is the next prime number after 3? ", "5"),
        ("What is the capital of Mongolia? ", "ulaanbaatar"),
        ("Which scientist formulated the uncertainty principle? ", "werner heisenberg"),
        ("What is the deepest known ocean trench? ", "mariana trench"),
        ("In what year did the Western Roman Empire traditionally fall? ", "476"),
    ],
}

def again():
    return input("Would you like to play again? (y/n): ").strip().lower() == "y"


prompt_to_play = True
while True:
    play = input("Would you like to do this trivia game? (y/n): ") if prompt_to_play else "y"
    if play == "n":
        sure = input("Are you sure?: (y/n)")
        if sure == "y":
            print("Bye!")
            break
    if play == "y":
        prompt_to_play = False

        print("pick a difficulty! (1-5)\n")
        print("1. Easy\n2. Normal\n3. Medium\n4. Hard\n5. Random\n")
        choose = input("choose here: ").lower().strip()
        modes = {
            "1": "easy",
            "easy": "easy",
            "2": "normal",
            "normal": "normal",
            "3": "medium",
            "medium": "medium",
            "4": "hard",
            "hard": "hard",
            "5": "random",
            "random": "random",
        }
        mode = modes.get(choose)

        if mode is None:
            print("Choose a mode from 1 to 5.")
            continue

        if mode == "random":
            selected_questions = [
                question
                for mode_questions in questions_by_mode.values()
                for question in mode_questions
            ]
        else:
            selected_questions = questions_by_mode[mode]

        try:
            count = int(input(f"How many questions? (1-{len(selected_questions)}): "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if not 1 <= count <= len(selected_questions):
            print("Choose a number within the listed range.")
            continue

        for question, answer in random.sample(selected_questions, count):
            guess = input(question).strip().lower()
            if guess == answer:
                print("Correct!")
            else:
                print(f"The answer is {answer}.")

        if not again():
            print("Bye!")
            break

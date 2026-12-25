#!/usr/bin/env python3
import random

TYPES = {
    "T": ("TSUNDERE", "It's not like you wanted a result or anything. Baka."),
    "Y": ("YANDERE", "Sweet! Loyal! Why do you have a folder named after them?"),
    "K": ("KUUDERE", "You have one facial expression and it's buffering."),
    "D": ("DANDERE", "You rehearsed 'hi' for an hour and said 'you too'."),
    "R": ("DEREDERE", "A golden retriever that somehow got a phone plan."),
    "H": ("HIMEDERE", "Peasants may now applaud your result."),
    "B": ("BAKADERE", "Zero thoughts. Immaculate vibes. Shoe on wrong foot."),
    "Z": ("DARUDERE", "You'd confess your love, but that requires sitting up."),
}

QUESTIONS = [
    ("Your crush says hi. You:", {
        "T": "'Ugh, what do YOU want?' (thrilled)",
        "D": "Make a noise only dogs can hear",
        "R": "HI!!! I MISSED YOU!!! it's been 4 minutes",
        "K": "Nod. That was plenty."}),
    ("They like someone else's post. You:", {
        "Y": "Have already researched this 'someone else'",
        "T": "Don't care. Mention not caring 11 times",
        "Z": "Saw it. Too tired to be jealous",
        "H": "Delete the internet. How dare it"}),
    ("You cook for them. It's:", {
        "B": "Cereal, somehow on fire",
        "T": "'Leftovers' you woke up at 5am to make",
        "R": "Heart-shaped everything",
        "Z": "A delivery app and a dream"}),
    ("Pick a weekend:", {
        "H": "Being admired, ideally from several angles",
        "D": "Plans cancelled. Bliss",
        "B": "Fighting a goose. Losing",
        "Y": "Whatever THEY are doing :)"}),
    ("They say 'we need to talk'. You:", {
        "K": "'Okay.' (internally: fire alarm)",
        "D": "Move to another country",
        "B": "'We ARE talking!' finger guns",
        "Y": "Block the door. Gently. With snacks"}),
    ("Your love language:", {
        "R": "All five, at once, loudly",
        "H": "Tribute",
        "K": "Silently fixing their Wi-Fi",
        "Z": "Napping in the same room"}),
]


def main():
    print("DERE TEST")
    scores = dict.fromkeys(TYPES, 0)
    for number, (question, answers) in enumerate(QUESTIONS, 1):
        print(f"\n{number}/{len(QUESTIONS)}  {question}")
        choices = list(answers.items())
        random.shuffle(choices)
        for i, (_, text) in enumerate(choices, 1):
            print(f"  {i}) {text}")
        reply = ""
        while reply not in ("1", "2", "3", "4"):
            reply = input("> ").strip()
        scores[choices[int(reply) - 1][0]] += 1

    best = max(scores.values())
    winner = random.choice([key for key in scores if scores[key] == best])
    name, roast = TYPES[winner]
    print(f"\n*drumroll*\n\nYou are a {name}.\n{roast}\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nRunning away from your feelings? Classic.")

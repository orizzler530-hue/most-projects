print("Weight Conversion")
print("-----------------")
print("Type: lbs, kg, oz, g, st, ton, or metric ton")

while True:
    weight_input = input("\nEnter the weight: ").strip()

    try:
        weight = float(weight_input)
    except ValueError:
        print("Oops, enter a number.")
        continue

    if weight < 0:
        print("Weight can't be negative.")
        continue

    unit = input("What unit is that in? ").strip().lower()

    if unit in ("lb", "lbs", "pound", "pounds"):
        kilograms = weight * 0.45359237
    elif unit in ("kg", "kgs", "kilogram", "kilograms"):
        kilograms = weight
    elif unit in ("oz", "ounce", "ounces"):
        kilograms = weight * 0.028349523125
    elif unit in ("g", "gram", "grams"):
        kilograms = weight / 1000
    elif unit in ("mg", "milligram", "milligrams"):
        kilograms = weight / 1000000
    elif unit in ("st", "stone", "stones"):
        kilograms = weight * 6.35029318
    elif unit in ("ton", "tonne", "tonnes", "metric ton", "metric tons"):
        kilograms = weight * 1000
    elif unit in ("us ton", "us tons", "uston", "short ton", "short tons"):
        kilograms = weight * 907.18474
    elif unit in ("uk ton", "uk tons", "ukton", "long ton", "long tons"):
        kilograms = weight * 1016.0469088
    else:
        print("I don't recognize that unit.")
        continue

    print(f"\nThat's about {round(kilograms, 3)} kg.")
    print(f"In pounds, that's about {round(kilograms / 0.45359237, 3)} lbs.")

    again = input("\nConvert another weight? (y/n): ").strip().lower()
    if again not in ("y", "yes"):
        print("Bye!")
        break
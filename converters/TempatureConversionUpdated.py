def get_unit(question):
    while True:
        unit = input(question).strip().upper()

        if unit in ("C", "F", "K"):
            return unit

        print("Please enter C, F, or K.")


def get_temperature():
    while True:
        answer = input("Enter the temperature: ").strip()

        try:
            return float(answer)
        except ValueError:
            print("Please enter a valid number.")


from_unit = get_unit(
    "Convert from Celsius, Fahrenheit, or Kelvin? (C/F/K): "
)
to_unit = get_unit(
    "Convert to Celsius, Fahrenheit, or Kelvin? (C/F/K): "
)
temperature = get_temperature()

if from_unit == "C":
    celsius = temperature
elif from_unit == "F":
    celsius = (temperature - 32) * 5 / 9
else:
    celsius = temperature - 273.15

if to_unit == "C":
    result = celsius
elif to_unit == "F":
    result = celsius * 9 / 5 + 32
else:
    result = celsius + 273.15

print(f"\nThe result is {round(result, 3)}°{to_unit}")
input("\nPress Enter to leave...")
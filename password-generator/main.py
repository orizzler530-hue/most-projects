# password generator python script made by object and orizzler530-hue



import secrets
import string

lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
symbols = "!@#$%^&*()-_=+?"

LEVELS = {
    "1": ("easy", 8, [lower]),
    "2": ("basic", 10, [lower, digits]),
    "3": ("medium", 12, [lower, upper, digits]),
    "4": ("strong", 16, [lower, upper, digits, symbols]),
    "5": ("demon", 24, [lower, upper, digits, symbols]),
}


def generate_password(level):
    name, length, groups = LEVELS[level]
    chars = "".join(groups)

    while True:
        password = "".join(secrets.choice(chars) for _ in range(length))
        if all(any(c in group for c in password) for group in groups):
            return password



def main():
    print("pwd generator")
    for key, (name, length, groups) in LEVELS.items():
        print(f"{key}. {name} ({length} characters)")
    print("0. Quit")

    while True:
        choice = input("\nchoose level (1-5 or 0 to quit): ").strip()
        if choice == "0":
            break
        if choice not in LEVELS:
            print("invalid choice, try again")
            continue
        print(f"ur password: {generate_password(choice)}")


if __name__ == "__main__":
    main()

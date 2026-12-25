ask = input("Would you like to convert some bytes? (y/n):  ").strip().lower()

def convert_bytes():
    choices = [
        "y",
        "n",
        "yes",
        "no",
        "Y",
        "N",
        "YES",
        "NO",
        "tb",
        "TB",
        "tB",
        "Tb",
        "gb",
        "GB",
        "gB",
        "Gb",
        "mb",
        "MB",
        "mB",
        "Mb",
        "kb",
        "KB",
        "kB",
        "Kb",
        "pb",
        "PB",
        "pB",
        "Pb",
        "byte",
        "Byte",
        "BYte",
        "BYTe",
        "BYTE",
        "bYte",
        "bYTe",
        "bYTE",
        "ByTe",
        "ByTE",
        "BYtE",
        "q",
        "Q",
        "quit",
        "Quit",
        "QUIT",
    ]
    while True:
        bytes_input = input(" (press 'q' to quit) Enter a size or a conversion (e.g. 1,000 megabytes or 100 MB to GB): ").strip()
        if bytes_input.lower() in ("q", "quit"):
            print("bye boi")
            break
        if bytes_input.lower() == "byte":
            bytes_input = input("Enter the number of bytes to convert: ").strip()
            if bytes_input.lower() in ("q", "quit"):
                print("bye boi")
                break

        parts = bytes_input.lower().replace(",", "").split()
        if not parts:
            print("Please enter a valid number and unit.")
            continue

        number = ""
        combined_unit = ""

        for character in parts[0]:
            if character.isdigit() or character in ".-":
                number += character
            else:
                combined_unit += character

        parts[0] = number
        if combined_unit:
            parts.insert(1, combined_unit)
        elif len(parts) == 1:
            parts.append("")

        if len(parts) == 2:
            amount_text = parts[0]
            unit = parts[1]
            target_unit = None
        elif len(parts) == 4 and parts[2] == "to":
            amount_text = parts[0]
            unit = parts[1]
            target_unit = parts[3]
        else:
            print("Please enter a valid number and unit.")
            continue

        unit_factors = {
            "": 1,
            "b": 1,
            "byte": 1,
            "bytes": 1,
            "kb": 1024,
            "kib": 1024,
            "kilobyte": 1024,
            "kilobytes": 1024,
            "kibibyte": 1024,
            "kibibytes": 1024,
            "mb": 1024**2,
            "mib": 1024**2,
            "megabyte": 1024**2,
            "megabytes": 1024**2,
            "mebibyte": 1024**2,
            "mebibytes": 1024**2,
            "gb": 1024**3,
            "gib": 1024**3,
            "gigabyte": 1024**3,
            "gigabytes": 1024**3,
            "gibibyte": 1024**3,
            "gibibytes": 1024**3,
            "tb": 1024**4,
            "tib": 1024**4,
            "terabyte": 1024**4,
            "terabytes": 1024**4,
            "tebibyte": 1024**4,
            "tebibytes": 1024**4,
            "pb": 1024**5,
            "pib": 1024**5,
            "petabyte": 1024**5,
            "petabytes": 1024**5,
            "pebibyte": 1024**5,
            "pebibytes": 1024**5,
        }
        unit_names = {
            1: "bytes",
            1024: "KiB",
            1024**2: "MiB",
            1024**3: "GiB",
            1024**4: "TiB",
            1024**5: "PiB",
        }
        if unit not in unit_factors or (
            target_unit is not None and target_unit not in unit_factors
        ):
            print("use bytes, KB, MB, GB, TB, or PB or else....")
            continue

        try:
            amount = float(amount_text)
            bytes_value = amount * unit_factors[unit]

            if target_unit is not None:
                print(
                    f"{amount_text} {unit_names[unit_factors[unit]]} = "
                    f"{bytes_value / unit_factors[target_unit]:,.2f} "
                    f"{unit_names[unit_factors[target_unit]]}"
                )
            else:
                print("Using binary units (1 KiB = 1,024 bytes).")
                print(f"{bytes_value:,.2f} bytes is equal to:")
                print(f"{bytes_value / 1024:,.2f} KiB")
                print(f"{bytes_value / 1024**2:,.2f} MiB")
                print(f"{bytes_value / 1024**3:,.2f} GiB")
                print(f"{bytes_value / 1024**4:,.2f} TiB")
                print(f"{bytes_value / 1024**5:,.2f} PiB")

            try_again = input("Would you like to try again? (y/n):  ").strip().lower()
            if try_again != "y":
                print("bye boi")
                break
        except ValueError:
            print("enter a valid number.")
            continue


if ask == "y":
    convert_bytes()
elif ask == "n":
    y_count = 0
    sure = input("Are you sure? (y/n):  ").strip().lower()
    if sure == "y":
        y_count += 1
        sure_2 = input("Are you really sure? (y/n):  ").strip().lower()
        if sure_2 == "y":
            y_count += 1
            sure_3 = input("Are you really really sure? (y/n):  ").strip().lower()
            if sure_3 == "y":
                y_count += 1
                sure_4 = input("Are you really really really sure? (y/n):  ").strip().lower()
                if sure_4 == "y":
                    y_count += 1
                    sure_5 = input("Are you really really really really sure? (y/n):  ").strip().lower()
                    if sure_5 == "y":
                        y_count += 1
                        if y_count == 5:
                            print("You are very sure. Goodbye.")
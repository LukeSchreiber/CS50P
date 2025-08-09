def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    # Rule 1: Length 2–6
    if not (2 <= len(plate) <= 6):
        return False

    # Rule 2: First two characters must be letters
    if not plate[:2].isalpha():
        return False

    # Rule 3: All characters must be alphanumeric
    if not plate.isalnum():
        return False

    # Rule 4 + 5: Numbers must be at the end, and can't start with '0'
    for i, char in enumerate(plate):
        if char.isdigit():
            if char == '0' and i == 2:
                return False
            # Once a number starts, everything after must be digits
            if not plate[i:].isdigit():
                return False
            break

    return True


if __name__ == "__main__":
    main()

# grocery.py

def main():
    items = {}

    while True:
        try:
            item = input().strip().lower()  # case-insensitive
            if item:  # ignore empty lines
                items[item] = items.get(item, 0) + 1
        except EOFError:
            print()
            break

    # Sort alphabetically and print in uppercase
    for item in sorted(items):
        print(f"{items[item]} {item.upper()}")


if __name__ == "__main__":
    main()

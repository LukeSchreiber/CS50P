def convert(fraction):
    x, y = map(int, fraction.split("/"))
    if y == 0:
        raise ZeroDivisionError
    if x > y or x < 0:
        raise ValueError
    return round((x / y) * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"

def main():
    while True:
        try:
            frac = input("Fraction: ")
            percent = convert(frac)
            print(gauge(percent))
            break
        except (ValueError, ZeroDivisionError):
            continue

if __name__ == "__main__":
    main()

from datetime import date
import sys
import inflect

_p = inflect.engine()


def parse_date(iso_str):
    try:
        return date.fromisoformat(iso_str) #check if the date is valid. If yes throw it in date object
    except ValueError:
        raise ValueError("Invalid date")


def minutes_since(born, today=None):
    today = today or date.today()
    if born > today:
        raise ValueError("Birth date in the future")
    days = (today - born).days
    return days * 24 * 60  # 1 day = 1 440 minutes


def to_words(n):
    words = _p.number_to_words(n, andword="", comma=True)
    return words.capitalize()


def main():
    iso = input("Date of Birth: ").strip()
    try:
        born = parse_date(iso)
        minutes = minutes_since(born)
        print(f"{to_words(minutes)} minutes")
    except ValueError:
        sys.exit()  # exit on invalid input


if __name__ == "__main__":
    main()

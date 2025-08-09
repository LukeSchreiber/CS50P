import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.match(r"^(\d{1,2})(:\d{2})? (AM|PM) to (\d{1,2})(:\d{2})? (AM|PM)$", s.strip())
    if not match:
        raise ValueError("Invalid format")

    def to_24h(hour_str, min_str, ampm):
        hour = int(hour_str)
        if not 1 <= hour <= 12:
            raise ValueError("Invalid hour")
        mins = 0 if min_str is None else int(min_str[1:])
        if not 0 <= mins <= 59:
            raise ValueError("Invalid minutes")
        if ampm == "AM":
            hour_24 = 0 if hour == 12 else hour
        else:
            hour_24 = 12 if hour == 12 else hour + 12
        return f"{hour_24:02d}:{mins:02d}"

    start = to_24h(match.group(1), match.group(2), match.group(3))
    end = to_24h(match.group(4), match.group(5), match.group(6))
    return f"{start} to {end}"


if __name__ == "__main__":
    main()

import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    return len(re.findall(r"\bum\b", s, re.IGNORECASE)) #find all - find the um's - \b for boundry words - ignorecase to ignore captilization


if __name__ == "__main__":
    main()

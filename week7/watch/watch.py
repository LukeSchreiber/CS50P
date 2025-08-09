import re
import sys

def main():
    print(parse(input("HTML: "))) #parse is a variable named parse not a python function

def parse(s):
    match = re.search(r'<iframe[^>]*src="https?://(www\.)?youtube\.com/embed/([^"]+)"[^>]*>', s) #find the pattern in a varibale called match
    if match:
        return f"https://youtu.be/{match.group(2)}"
    return None

if __name__ == "__main__":
    main()

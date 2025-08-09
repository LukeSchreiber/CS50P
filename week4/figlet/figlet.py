import sys
import random
from pyfiglet import Figlet

def main():
    figlet = Figlet()
    fonts = figlet.getFonts()

    # Check command-line arguments
    if len(sys.argv) == 1:
        # No args → pick random font
        font = random.choice(fonts)
        figlet.setFont(font=font)
    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        if sys.argv[2] in fonts:
            figlet.setFont(font=sys.argv[2])
        else:
            sys.exit("Invalid usage")
    else:
        sys.exit("Invalid usage")

    # Prompt for text
    text = input("Input: ")
    print(figlet.renderText(text))


if __name__ == "__main__":
    main()

import sys
import os
from PIL import Image, ImageOps

VALID_EXTS = {".jpg", ".jpeg", ".png"}

def main():
    # Arg count
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    in_path = sys.argv[1]
    out_path = sys.argv[2]

    in_ext = os.path.splitext(in_path)[1].lower()
    out_ext = os.path.splitext(out_path)[1].lower()

    # Validate extensions
    if in_ext not in VALID_EXTS:
        sys.exit("Invalid input")
    if out_ext not in VALID_EXTS:
        sys.exit("Invalid output")

    # Must match
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")

    try:
        with Image.open(in_path) as img, Image.open("shirt.png") as shirt:
            fitted = ImageOps.fit(img, shirt.size)
            # Use shirt as its own mask (alpha channel)
            fitted.paste(shirt, (0, 0), shirt)
            fitted.save(out_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")

if __name__ == "__main__":
    main()

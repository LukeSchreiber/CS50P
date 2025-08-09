import sys

# Check for correct number of arguments
if len(sys.argv) != 2:
    sys.exit("Too few command-line arguments")

# Check for .py file extension
if not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python file")

# Try opening the file
try:
    count = 0
    with open(sys.argv[1]) as file:
        for line in file:
            stripped = line.strip()
            if stripped == "" or stripped.startswith("#"):
                continue
            count += 1
    print(count)

except FileNotFoundError:
    sys.exit("File does not exist")

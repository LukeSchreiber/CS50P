import csv
import sys

# Check for correct number of command-line arguments
if len(sys.argv) != 3:
    sys.exit("Usage: python scourgify.py input.csv output.csv")

# Read input file and write to output file
try:
    with open(sys.argv[1]) as input_file:
        reader = csv.DictReader(input_file)

        with open(sys.argv[2], "w", newline="") as output_file:
            writer = csv.DictWriter(output_file, fieldnames=["first", "last", "house"])
            writer.writeheader()

            for row in reader:
                last, first = row["name"].split(", ")
                writer.writerow({
                    "first": first,
                    "last": last,
                    "house": row["house"]
                })

except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")

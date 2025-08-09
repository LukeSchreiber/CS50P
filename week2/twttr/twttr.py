# twttr.py: Remove vowels from user input string
def shorten(text):
    vowels = "aeiouAEIOU"  # Define vowels (both lowercase and uppercase)
    result = ""  # empty string to build output
    for char in text:  # Iterate through each character
        if char not in vowels:  # Keep non-vowel characters
            result += char
    return result

# Main program
def main():
    # Prompt user for input
    text = input("Input: ")
    # Remove vowels and get result
    result = shorten(text)
    # Print the result
    print("Output:", result)

# Run the program
if __name__ == "__main__":
    main()

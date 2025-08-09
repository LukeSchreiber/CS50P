# Transcript Analyzer
#### Video Demo: https://www.youtube.com/watch?v=waU7zEpJu28

## Description
Transcript Analyzer is a Python command-line tool I wrote to make long transcripts easier to go through. It’s meant for text files from lectures, meetings, interviews, or anything else where you have a lot of spoken content written down and don’t want to read every single word to remember the key points. I often end up with big walls of text from captions or notes, and I wanted something that could quickly tell me what’s important.

When you run the program, it does three main things. First, it gives you a short summary by printing the first N sentences from the transcript. This isn’t AI-generated — it’s intentionally simple so you can get a quick, predictable overview. Second, it finds the most common words that are at least four characters long and shows you how often they appear. This way, you can see right away which topics or names keep coming up. Finally, it creates a few fill-in-the-blank quiz questions from the first part of the transcript so you can check how much you remember. The quiz is basic, but it’s an easy way to turn reading into something interactive.

I designed the program to be lightweight and easy to run anywhere Python works. It doesn’t rely on external libraries beyond what Python already includes, so you don’t have to install anything special. The code is split into small functions for loading the transcript, cleaning the text, summarizing, finding top terms, and making quiz questions. This makes it easier to test each part and change things later if I want to.

In the future, I might improve the term extraction by filtering out common “stop words” like “the” or “and,” make the quiz questions a bit smarter, or even add a more advanced summarization method. But for now, the focus was on keeping it simple and functional while still being genuinely useful.


When you run it, it does three main things:
1. **Summary** – Shows the first N sentences so you can get the gist right away.
2. **Top Terms** – Lists the most common words (4+ letters) with how many times they show up.
3. **Quiz** – Makes simple fill-in-the-blank questions from the first few sentences so you can test yourself.

I wanted something quick and lightweight, so it doesn’t use any fancy AI libraries — just plain Python. That way it works anywhere without needing to install a bunch of extra stuff.

## How It Works

Here’s the basic flow:
- `load_transcript()` – Reads the file into memory.
- `clean_text()` – Strips punctuation, lowercases everything, and splits into words.
- `summarize()` – Grabs the first N sentences for the summary.
- `extract_terms()` – Counts up the most frequent words that are at least 4 letters.
- `make_quiz()` – Picks a word in a sentence to blank out for a quiz question.
- `main()` – Handles command-line arguments and runs everything in order.

## Usage

Example command:
```bash
python project.py transcript.txt -s 3 -t 5 -q 3

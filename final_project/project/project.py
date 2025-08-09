import argparse
import re
from collections import Counter
from typing import List, Tuple

def load_transcript(path: str) -> str:
    """Load the transcript from a .txt file.

    Handles empty files by returning an empty string.
    """
    try:
        with open(path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return ""  # Treat missing file as empty for simplicity

def clean_text(text: str) -> List[str]:
    """Clean the text: remove punctuation, lowercase, and split into words.

    Returns an empty list for empty input.
    """
    if not text:
        return []
    text = re.sub(r'[^\w\s]', '', text)
    text = text.lower()
    words = text.split()
    return words

def summarize(text: str, sentences: int) -> str:
    """Summarize by getting the first N sentences.

    Uses regex for splitting. Handles sentences <= 0 by returning empty string,
    and fewer sentences than requested by returning all available.
    """
    if sentences <= 0:
        return ""
    all_sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    summary_sentences = all_sentences[:sentences]
    return ' '.join(summary_sentences)

def extract_terms(text: str, top: int, min_len: int = 4) -> List[Tuple[str, int]]:
    """Extract top N most common words, skipping those shorter than min_len.

    Handles top <= 0 by returning empty list, empty text by empty list.
    """
    if top <= 0:
        return []
    words = clean_text(text)
    filtered_words = [word for word in words if len(word) >= min_len]
    word_counts = Counter(filtered_words)
    top_terms = word_counts.most_common(top)
    return top_terms

def make_quiz(text: str, count: int, blank_index: int = 2) -> List[Tuple[str, str]]:
    """Make a simple fill-in-the-blank quiz from first N sentences.

    Blanks the word at blank_index if sentence has enough words.
    Handles count <= 0 by empty list, short sentences by skipping.
    """
    if count <= 0:
        return []
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    quiz = []
    for i in range(min(count, len(sentences))):
        sentence = sentences[i]
        words = sentence.split()
        if len(words) > blank_index:
            answer = words[blank_index]
            words[blank_index] = '_____'
            question = ' '.join(words)
            quiz.append((question, answer))
    return quiz

def main():
    parser = argparse.ArgumentParser(description="Process a transcript: summarize, extract terms, and make quiz.")
    parser.add_argument("path", help="Path to the .txt transcript file")
    parser.add_argument("-s", "--sentences", type=int, default=3, help="Number of sentences for summary")
    parser.add_argument("-t", "--top", type=int, default=5, help="Number of top terms to extract")
    parser.add_argument("-q", "--quiz", type=int, default=3, help="Number of quiz questions")

    args = parser.parse_args()

    text = load_transcript(args.path)

    # Output summary
    print("Summary:")
    print(summarize(text, args.sentences))
    print("\n")

    # Output top terms
    print("Top Terms:")
    terms = extract_terms(text, args.top)
    for term, freq in terms:
        print(f"{term}: {freq}")
    print("\n")

    # Output quiz
    print("Quiz:")
    quiz_items = make_quiz(text, args.quiz)
    for i, (question, answer) in enumerate(quiz_items, 1):
        print(f"Question {i}: {question}")
        print(f"Answer: {answer}")
        print("")

if __name__ == "__main__":
    main()

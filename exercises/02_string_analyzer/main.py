
# String Analyzer

from collections import Counter


def analyze_string(text):
    """Analyze a string and return its statistics."""

    # Split the text into words
    words = text.split()

    # Count the words
    word_count = Counter(
        word.casefold() for word in words
    )

    # Count characters, excluding whitespace
    char_count = Counter(
        char.casefold()
        for char in text
        if not char.isspace()
    )

    # Find the most frequent character
    most_common_char = char_count.most_common(1)

    return {
        "total_words": len(words),
        "total_characters": len(text),
        "most_common_character": most_common_char,
        "word_count": word_count
    }


def display_results(result):
    """Display the analysis results."""

    print("\nString Analysis")
    print("--------------------")

    print("Number of words:", result["total_words"])

    print(
        "Number of characters:",
        result["total_characters"]
    )

    if result["most_common_character"]:

        char, count = result["most_common_character"][0]

        print("Most frequent character:", char)
        print("Character frequency:", count)

    else:
        print("No characters to analyze.")

    print("\nWord frequencies:")

    for word, count in result["word_count"].items():
        print(word, ":", count)


def main():

    text = input("Enter a string: ")

    result = analyze_string(text)

    display_results(result)


if __name__ == "__main__":
    main()

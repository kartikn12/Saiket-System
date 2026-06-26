from collections import Counter
import string
import os

FILE_NAME = "note.txt"


def analyze_file():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            text = file.read()

        lines = text.splitlines()
        words = text.split()
        characters = len(text)

        # Remove punctuation and convert to lowercase
        cleaned_words = []

        for word in words:
            word = word.lower().strip(string.punctuation)
            if word:
                cleaned_words.append(word)

        frequency = Counter(cleaned_words)

        print("\n" + "=" * 60)
        print("            WORD COUNT ANALYSIS")
        print("=" * 60)

        print(f"Total Lines      : {len(lines)}")
        print(f"Total Words      : {len(cleaned_words)}")
        print(f"Total Characters : {characters}")

        print("\nTop 10 Most Common Words")
        print("-" * 40)

        for word, count in frequency.most_common(10):
            print(f"{word:<15} {count}")

        save_report(len(lines), len(cleaned_words), characters, frequency)

    except FileNotFoundError:
        print(f"\nError: '{FILE_NAME}' not found.")

    except PermissionError:
        print("\nPermission Denied.")

    except Exception as e:
        print("\nError:", e)


def save_report(lines, words, characters, frequency):
    with open("analysis_report.txt", "w", encoding="utf-8") as file:

        file.write("WORD COUNT ANALYSIS\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Total Lines      : {lines}\n")
        file.write(f"Total Words      : {words}\n")
        file.write(f"Total Characters : {characters}\n\n")

        file.write("Word Frequency\n")
        file.write("-" * 30 + "\n")

        for word, count in frequency.most_common():
            file.write(f"{word:<15} {count}\n")

    print("\nAnalysis saved to 'analysis_report.txt'")


def main():

    while True:

        print("\n" + "=" * 50)
        print("           WORD COUNT TOOL")
        print("=" * 50)
        print("1. Analyze File")
        print("2. Exit")
        print("=" * 50)

        choice = input("Enter your choice: ")

        if choice == "1":
            analyze_file()

        elif choice == "2":
            print("\nThank You!")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()
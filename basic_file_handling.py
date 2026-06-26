import os


FILE_NAME = "notes.txt"


def create_file():
    """Create the file if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            file.write("Python is a powerful programming language.\n")
            file.write("Python is easy to learn.\n")
            file.write("Practice Python every day.\n")
        print(f"\n'{FILE_NAME}' created successfully.")


def read_file():
    """Read and display file contents."""
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()

        print("\n========== FILE CONTENT ==========")

        if data.strip():
            print(data)
        else:
            print("File is empty.")

        print("==================================")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


def find_word():
    """Search for a word in the file."""
    try:
        word = input("\nEnter word to find: ")

        with open(FILE_NAME, "r") as file:
            data = file.read()

        count = data.lower().count(word.lower())

        if count > 0:
            print(f"'{word}' found {count} time(s).")
        else:
            print(f"'{word}' not found.")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


def replace_word():
    """Replace a word in the file."""
    try:
        old_word = input("\nEnter word to replace: ")
        new_word = input("Enter new word: ")

        with open(FILE_NAME, "r") as file:
            data = file.read()

        if old_word.lower() not in data.lower():
            print(f"'{old_word}' not found.")
            return

        updated_data = data.replace(old_word, new_word)

        with open(FILE_NAME, "w") as file:
            file.write(updated_data)

        print("\nWord replaced successfully.")

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)


def append_text():
    """Add new text to the file."""
    try:
        text = input("\nEnter text to add: ")

        with open(FILE_NAME, "a") as file:
            file.write(text + "\n")

        print("Text added successfully.")

    except Exception as e:
        print("Error:", e)


def menu():
    print("\n" + "=" * 40)
    print("      BASIC FILE HANDLING")
    print("=" * 40)
    print("1. Read File")
    print("2. Find Word")
    print("3. Replace Word")
    print("4. Add New Text")
    print("5. Exit")
    print("=" * 40)


def main():
    create_file()

    while True:
        menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            read_file()

        elif choice == "2":
            find_word()

        elif choice == "3":
            replace_word()

        elif choice == "4":
            append_text()

        elif choice == "5":
            print("\nThank you!")
            break

        else:
            print("Invalid choice. Please enter 1 to 5.")


if __name__ == "__main__":
    main()
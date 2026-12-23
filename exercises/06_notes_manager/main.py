
from pathlib import Path

# Define the notes file path
NOTES_FILE = Path(__file__).resolve().parent / "notes.txt"


# Add a new note to the file
def add_note():
    note = input("Enter your note: ").strip()

    if not note:
        print("Note cannot be empty!")
        return

    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(note + "\n")

    print("Note saved successfully!")


# Display all saved notes
def show_notes():
    if not NOTES_FILE.exists():
        print("No notes have been saved yet.")
        return

    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        notes = file.readlines()

    if not notes:
        print("No notes have been saved yet.")
        return

    print("\n--- All Saved Notes ---")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note.strip()}")

    print("-----------------------")


# Main program
def main():
    while True:
        print("\n===== Notes Manager =====")
        print("1. Add a new note")
        print("2. Show all notes")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_note()

        elif choice == "2":
            show_notes()

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

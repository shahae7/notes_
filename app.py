notes = []

while True:
    print("\n1. Add Note")
    print("2. View Notes")
    print("3. Delete Note")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)
        print("Added!")

    elif choice == "2":
        if not notes:
            print("No notes yet")
        else:
            for i, n in enumerate(notes):
                print(f"{i}: {n}")

    elif choice == "3":
        index = int(input("Enter index: "))
        if index < len(notes):
            notes.pop(index)
            print("Deleted!")
        else:
            print("Invalid index")

    elif choice == "4":
        break

    else:
        print("Invalid choice")
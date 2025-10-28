def show_results():
    try:
        # "with open" ouvre le fichier "log.txt" en mode lecture ("r") et le ferme automatiquement à la fin
        with open("log.txt", "r") as log:
            content = log.read()  # lit tout le contenu du fichier
            if content:  # si le fichier n'est pas vide
                print("\n--- ALL RESULTS ---")
                print(content)
            else:
                print("No results yet.")
    except OSError:
        # Si le fichier n'existe pas ou qu'il y a un problème de lecture
        print("No results yet.")

def clear_results():
    # Ouvre le fichier en mode écriture ("w") pour le vider
    with open("log.txt", "w") as log:
        log.write("")  # écrit une chaîne vide → fichier effacé
    print("Results cleared.")

while True:
    print("\nChoose an option:")
    print("1 - View log")
    print("2 - Clear log")
    print("3 - Exit")

    choice = input("Enter your choice: ").strip()
    
    if choice == "1":
        show_results()
    elif choice == "2":
        clear_results()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
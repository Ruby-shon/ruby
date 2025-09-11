def manager_menu():
    movies = ["Zootopia 2", "Wicked: For Good", "Spongebob", "Arcane", "Sherlock Holmes", "Barbie"]

    while True:
        print("\n>> Cinema Manager Menu <<")
        print("1 - View Movies")
        print("2 - Add Movie")
        print("3 - Update Movie")
        print("4 - Remove Movie")
        print("5 - Exit")

        try:
            selection = int(input("Select from options 1 to 5: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if selection == 1:
            print("\nCurrent Movies:")
            if not movies:
                print("No movies available.")
            else:
                for i, movie in enumerate(movies, 1):
                    print(f"{i}. {movie}")

        elif selection == 2:
            new_movie = input("Enter movie name to add: ")
            if new_movie:
                movies.append(new_movie)
                print(f"'{new_movie}' added to the list.")
            else:
                print("Movie name cannot be empty.")

        elif selection == 3:
            if not movies:
                print("No movies to update.")
                continue

            print("\nSelect a movie to update:")
            for i, movie in enumerate(movies, 1):
                print(f"{i}. {movie}")

            try:
                index = int(input("Enter the number of the movie to update: ")) - 1
                if 0 <= index < len(movies):
                    new_name = input(f"Enter new name for '{movies[index]}': ")
                    new_time = 
                    if new_name:
                        movies[index] = new_name
                        print(f"Movie updated to '{new_name}'.")
                    else:
                        print("Movie name cannot be empty.")
                else:
                    print("Invalid movie number.")
            except ValueError:
                print("Please enter a valid number.")

        elif selection == 4:
            if not movies:
                print("No movies to remove.")
                continue

            print("\nSelect a movie to remove:")
            for i, movie in enumerate(movies, 1):
                print(f"{i}. {movie}")

            try:
                index = int(input("Enter the number of the movie to remove: ")) - 1
                if 0 <= index < len(movies):
                    removed = movies.pop(index)
                    print(f"'{removed}' removed from the list.")
                else:
                    print("Invalid movie number.")
            except ValueError:
                print("Please enter a valid number.")

        elif selection == 5:
            print("Exiting Cinema Manager Menu.")
            break

        else:
            print("Please select a number from 1 to 5.")

# Run the menu
manager_menu()

# List of available movies
movies = ["Zootopia 2", "Wicked: For Good", "Spongebob", "Arcane", "Sherlock Holmes", "Barbie"]

# List of available auditoriums
auditoriums = ["Auditorium 1", "Auditorium 2", "Auditorium 3"]

# List to store showtime schedules
showtimes = []  # Each showtime will be a dictionary: {"movie": ..., "auditorium": ..., "time": ...}

# -------------------------------
# Functions
# -------------------------------

def display_movies():
    print("\n--- Available Movies ---")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")

def display_auditoriums():
    print("\n--- Available Auditoriums ---")
    for i, aud in enumerate(auditoriums, start=1):
        print(f"{i}. {aud}")

def add_showtime(movie, auditorium, time):
    """Add a new showtime schedule"""
    new_showtime = {
        "movie": movie,
        "auditorium": auditorium,
        "time": time
    }
    showtimes.append(new_showtime)
    print(f"\n✅ Showtime added: {movie} at {time} in {auditorium}")

def view_showtimes():
    """Display all scheduled showtimes"""
    if not showtimes:
        print("\n No showtimes scheduled yet.")
        return
    
    print("\n--- Current Showtime Schedule ---")
    for i, s in enumerate(showtimes, start=1):
        print(f"{i}. {s['movie']} | {s['auditorium']} | {s['time']}")

def remove_showtime(index):
    """Remove a showtime by its index"""
    if 0 <= index < len(showtimes):
        removed = showtimes.pop(index)
        print(f"\n Removed showtime: {removed['movie']} at {removed['time']} in {removed['auditorium']}")
    else:
        print("\n Invalid index. Cannot remove showtime.")

# -------------------------------
# Menu System
# -------------------------------

def menu():
    while True:
        print("\n==== Cinema Showtime Management ====")
        print("1. View Movies")
        print("2. Add Showtime")
        print("3. View Showtimes")
        print("4. Remove Showtime")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            display_movies()
        
        elif choice == "2":
            display_movies()
            movie_index = int(input("Select movie number: ")) - 1
            if 0 <= movie_index < len(movies):
                movie = movies[movie_index]
            else:
                print(" Invalid movie selection.")
                continue

            display_auditoriums()
            auditorium_index = int(input("Select auditorium number: ")) - 1
            if 0 <= auditorium_index < len(auditoriums):
                auditorium = auditoriums[auditorium_index]
            else:
                print(" Invalid auditorium selection.")
                continue

            time = input("Enter showtime (e.g., 14:30 or 7:00 PM): ")

            add_showtime(movie, auditorium, time)

        elif choice == "3":
            view_showtimes()

        elif choice == "4":
            view_showtimes()
            if showtimes:
                index = int(input("Enter showtime number to remove: ")) - 1
                remove_showtime(index)

        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break

        else:
            print(" Invalid choice, please try again.")

# -------------------------------
# Run the program
# -------------------------------
menu()

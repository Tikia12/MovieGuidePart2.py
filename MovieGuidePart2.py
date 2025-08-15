import os

FILENAME = "movies.txt" 

def initialize_file():
    if not os.path.isfile(FILENAME):
        with open(FILENAME, "w") as file:
            file.write("Cat on a Hot Tine Roof\n")
            file.write("On the Waterfront\n")
            file.write("Monty Python and the holy grail\n")

def list_movies():
    with open(FILENAME, "r") as file:
        movies = file.readlines()
        if not movies:
            print("There are no movies in your list.")
        else:
            for i, movie in enumerate(movies, start=1):
                print(f"{i}. {movie.strip()}")

def add_movie():
    movie = input("Movie: ").strip()
    with open(FILENAME, "a") as file:
        file.write(movie + "\n")
        print(f"{movie} was added.")

def delete_movie():
    list_movies()
    try:
        number = int(input("Number: "))
        with open(FILENAME, "r") as file:
            movies = file.readlines()
        if 1 <= number <= len(movies):
            removed = movies.pop(number - 1).strip()
            with open(FILENAME, "w") as file:
                file.writelines(movies)
            print(f"{removed} was deleted.")
        else:
            print("Invalid movie number.")
    except ValueError:
        print("Please enter a valid number.")

def show_menu():
    print("The Movie List program\n")
    print("COMMAND MENU")
    print("list - List all movies") 
    print("add - Add a movie")
    print("del - Delete a movie")
    print("exit - Exit program")

def main():
    initialize_file()
    show_menu()
    while True:
        command = input("\nCommand: ").lower().strip()
        if command == "list":
            list_movies()
        elif command == "add":
            add_movie()
        elif command == "del":
            delete_movie()
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.")

if __name__ == "__mani__":
    main()
# Movie Rating System

class Movie:
    def __init__(self, name):
        self.name = name
        self.ratings = []

    def add_rating(self, rating):
        if 1 <= rating <= 5:
            self.ratings.append(rating)
        else:
            print("Rating must be between 1 & 5")

    def average_rating(self):
        if len(self.ratings) == 0:
            return 0
        return sum(self.ratings) / len(self.ratings)

    def show(self):
        print(
            f"{self.name} - Avg: {self.average_rating():.2f} ({len(self.ratings)} ratings)")


movies = []


def find_movie_by_name(name):
    for movie in movies:
        if movie.name.lower() == name.lower():
            return movie
    return None


def add_movie():
    name = input("Enter movie name: ")

    if find_movie_by_name(name):
        print("Movie already exists")
        return

    movie = Movie(name)
    movies.append(movie)
    print("Movie added successfully")


def add_rating():
    name = input("Enter movie name: ")
    movie = find_movie_by_name(name)

    if movie is None:
        print("Movie not found")
        return

    try:
        rating = int(input("Enter rating (1-5): "))
        if 1 <= rating <= 5:
            movie.add_rating(rating)
            print("Rating added")
        else:
            print("Rating must be between 1 & 5")
    except ValueError:
        print("Invalid rating")


def show_all():
    if len(movies) == 0:
        print("No movies available")
        return

    print("\nMovies:")
    for movie in movies:
        movie.show()


def find_movie():
    name = input("Enter movie name: ")
    movie = find_movie_by_name(name)

    if movie:
        movie.show()
    else:
        print("Movie not found")


def delete_movie():
    name = input("Enter movie name to delete: ")
    movie = find_movie_by_name(name)

    if movie:
        movies.remove(movie)
        print("Movie deleted")
    else:
        print("Movie not found")


def top_movie():
    if not movies:
        print("No movies available")
        return

    movie = max(movies, key=lambda m: m.average_rating())
    print("\nTop Rated Movie:")
    movie.show()


def lowest_movie():
    if not movies:
        print("No movies available")
        return

    movie = min(movies, key=lambda m: m.average_rating())
    print("\nLowest Rated Movie: ")
    movie.show()


def sort_movies():
    if not movies:
        print("No movies available")
        return

    sorted_movies = sorted(
        movies, key=lambda m: m.average_rating(), reverse=True)

    print("\nMovies Sorted by Rating:")
    for movie in sorted_movies:
        movie.show()


def extra_menu():
    extra_options = {
        "1": show_all,
        "2": find_movie,
        "3": delete_movie,
        "4": top_movie,
        "5": lowest_movie,
        "6": sort_movies
    }
    while True:
        print("\nExtra Options")
        print("1. Show All Movies")
        print("2. Find Movie")
        print("3. Delete Movie")
        print("4. Top Rated Movie")
        print("5. Lowest Rated Movie")
        print("6. Sort Movies by Rating")
        print("0. Back")

        choice = input("Choose an option: ")

        if choice == "0":
            return

        if choice in extra_options:
            extra_options[choice]()
        else:
            print("Invalid choice.")


def main_menu():
    menu = {
        "1": add_movie,
        "2": add_rating,
        "3": extra_menu
    }
    while True:
        print("\nMovie Rating System")
        print("1. Add Movie")
        print("2. Add Rating")
        print("3. Extra options")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "0":
            print("Goodbye!")
            break
        if choice in menu:
            menu[choice]()
        else:
            print("Invalid choice.")


main_menu()

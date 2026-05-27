from abc import ABC, abstractmethod

# ----------------------------
# Global Data
# ----------------------------
movies = {}
users = {}

# ----------------------------
# Recommendation Strategy
# ----------------------------
class RecommendationStrategy(ABC):

    @abstractmethod
    def recommend(self, username):
        pass


class GenreRecommendation(RecommendationStrategy):

    def recommend(self, username):

        try:
            if username not in users:
                print("User not found!")
                return

            print("Recommendations:")

            user_like = users[username]["like"]
            watched = users[username]["watched"]

            found = False

            for movie, genre in movies.items():

                if movie not in watched and genre == user_like:
                    print("-", movie)
                    found = True

            if not found:
                print("No recommendations available.")

        except Exception as e:
            print("Error while recommending movies:", e)


# ----------------------------
# Movie System Class
# ----------------------------
class MovieSystem:

    def add_movie(self):

        try:
            title = input("Movie name: ").lower().strip()
            genre = input("Genre: ").lower().strip()

            if title == "" or genre == "":
                print("Invalid input!")
                return

            movies[title] = genre

            print("Movie added successfully!")

        except Exception as e:
            print("Error while adding movie:", e)

    def add_user(self):

        try:
            name = input("User name: ").lower().strip()
            like = input("Favorite genre: ").lower().strip()

            if name == "" or like == "":
                print("Invalid input!")
                return

            users[name] = {
                "like": like,
                "watched": []
            }

            print("User added successfully!")

        except Exception as e:
            print("Error while adding user:", e)

    def watch_movie(self):

        try:
            name = input("User: ").lower().strip()
            movie = input("Movie: ").lower().strip()

            if name in users and movie in movies:

                if movie not in users[name]["watched"]:
                    users[name]["watched"].append(movie)
                    print("Movie marked as watched!")

                else:
                    print("Movie already watched!")

            else:
                print("User or movie not found!")

        except Exception as e:
            print("Error while watching movie:", e)

    def show_history(self):

        try:
            name = input("User: ").lower().strip()

            if name not in users:
                print("User not found!")
                return

            print("Watch History:")

            if len(users[name]["watched"]) == 0:
                print("No movies watched yet.")
                return

            for movie in users[name]["watched"]:
                print("-", movie)

        except Exception as e:
            print("Error while showing history:", e)


# ----------------------------
# Main Program
# ----------------------------
system = MovieSystem()
strategy = GenreRecommendation()

while True:

    try:
        print("\n===== MOVIE RECOMMENDATION SYSTEM =====")
        print("1. Add Movie")
        print("2. Add User")
        print("3. Watch Movie")
        print("4. Recommend Movies")
        print("5. Show History")
        print("6. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            system.add_movie()

        elif choice == "2":
            system.add_user()

        elif choice == "3":
            system.watch_movie()

        elif choice == "4":
            name = input("User: ").lower().strip()
            strategy.recommend(name)   # Polymorphism used here

        elif choice == "5":
            system.show_history()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Wrong choice!")

    except Exception as e:
        print("Unexpected error:", e)

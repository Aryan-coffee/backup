data=[
     { "name": "Forrest Gump", "year": 1994, "duration": 142, "genres": ["Drama", "Romance"] },
{ "name": "Avengers: Endgame", "year": 2019, "duration": 181, "genres": ["Action",
"Adventure", "Drama"] }, { "name": "Back to the Future", "year": 1985, "duration": 114,
"genres": ["Adventure", "Comedy", "Sci-Fi"] } ]
def input_int(prompt):
    while True:
        value = input(prompt)
        try:
            num = int(value)
            if num >= 1:
                return num
            else:
                print("Please enter a number greater than or equal to 1.")
        except ValueError:
            print("Invalid input. Please enter an integer.")


def input_something(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        else:
            print("Input cannot be empty.")

print("Welcome to the Movie Admin System!")
while True:
    print("Choose [a]dd, [l]ist, [s]earch, [v]iew, [d]elete or [q]uit.")
    choice=input("Enter a Choice:").lower()
    #add movie
    if choice == "a":
        name=input_something("Enter a Movie name : ")
        year=input_int("Enter a release year : ")
        duration=input_int("Enter a duration (minutes): ") # Changed to input_int for duration

        genres_list=[] # Changed variable name to avoid conflict with `genres` in loop
        while True:
            genres_input=input_something("Enter genres (comma-separated): ") # Corrected to take input
            genres_list = [g.strip() for g in genres_input.split(",") if g.strip() != ""]
            if len(genres_list)>0:
                break
            else:
                print("Please enter at least one genre")

        movie={ # Corrected 'moive' to 'movie'
            "name": name,
            "year": year,
            "duration": duration,
            "genres": genres_list,

        }
        data.append(movie)
        print("Movie added successfully ")
    #list movies
    elif choice == 'l': # Corrected indentation
        if len(data) == 0:
            print("No movies saved.")
        else:
            for index, movie in enumerate(data):
                print(f"{index + 1}) {movie['name']} ({movie['year']})")
    #search movies
    elif choice =='s': # Corrected indentation
        if len(data)==0: # Corrected extra quote
            print("No movies saved.")
        else:
            term = input_something("Enter search term: ").lower()
            found=False # Corrected 'false' to 'False'
            for index, movie in enumerate(data):
                if term in movie ['name'].lower():
                    print(f"{index+1}) {movie['name']} ({movie['year']})")
                    found = True
            if not found:
                print("No matching movie found.")
    #view movie details
    elif choice =="v": # Corrected indentation
        if len(data)==0:
            print("No movies saved.")
        else:
            index=input_int("Enter movie index number:")
            if 1<=index <=len(data):
                movie =data[index-1]
                genres_str=",".join(movie["genres"])
                print(f"\nName: {movie['name']}")
                print(f"Year: {movie['year']}")
                print(f"Duration: {movie['duration']} minutes")
                print(f"Genres: {genres_str}")
            else:
                print("Invalid index number.")

    #delete movie
    elif choice =='d': # Corrected indentation
        if len(data)==0:
            print("No movie saved.")
        else:
            index=input_int("Enter movie index number to delete :")
            if 1<=index <=len(data):
                removed =data.pop(index-1)
                print(f"Deleted movie: {removed['name']}")
            else:
                print("Invalid index number.")

    # QUIT
    elif choice == 'q': # Corrected indentation
        print("Goodbye!")
        break

    # INVALID CHOICE
    else: # Corrected indentation
        print("Invalid choice.")
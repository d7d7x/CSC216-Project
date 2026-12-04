# Owner: Person 3
# Question: Which genre increases the chance that audiences like a movie?

import pandas as pd
import matplotlib.pyplot as plt


# read the clean file :

df = pd.read_csv("data/movies_clean.csv")
print("Total movies loaded:", len(df))


# remove movies with no genre :

# an empty genre list is saved as the text "[]"
df = df[df["genres"] != "[]"]
print("Movies with at least one genre:", len(df))


# count each genre with a for loop :

# the genre list agreed in the work split
genre_list = ["Drama", "Comedy", "Action", "Horror", "Romance", "Thriller", "Crime",
              "Adventure", "Science Fiction", "Family", "Fantasy", "Animation",
              "Mystery", "History", "War", "Western", "Music"]

rows = []
for genre in genre_list:
    # the genres column is text like [{"id": 18, "name": "Drama"}, ...]
    # the quotes make sure we match the whole genre name
    has_genre = df["genres"].str.contains('"' + genre + '"', regex=False)
    genre_movies = df[has_genre]

    rows.append({
        "genre": genre,
        "movie_count": len(genre_movies),
        "good_percent": round((genre_movies["vote_average"] >= 7).mean() * 100, 1),
        "average_rating": round(genre_movies["vote_average"].mean(), 2),
    })


# put the results in a table and sort it :

genre_table = pd.DataFrame(rows)

# a genre with fewer than 50 movies is too small to compare
small_genres = genre_table[genre_table["movie_count"] < 50]["genre"].tolist()
print("\nGenres removed (fewer than 50 movies):", small_genres)
genre_table = genre_table[genre_table["movie_count"] >= 50]

genre_table = genre_table.sort_values("good_percent", ascending=False)
print("\nGood movies (rating 7+) per genre:")
print(genre_table.to_string(index=False))


# Chart 6: horizontal bar chart :

fig, ax = plt.subplots(figsize=(10, 6))
# barh draws the first row at the bottom, so reverse the order to put the highest on top
ax.barh(genre_table["genre"][::-1], genre_table["good_percent"][::-1], color="steelblue")
ax.set(title="Chart 6: Percentage of good movies (rating 7+) by genre",
       xlabel="Good movies (%)",
       ylabel="Genre")
fig.tight_layout()
fig.savefig("outputs/chart6_good_by_genre.png")
plt.show()


# top 3 and bottom 3 genres :

print("\nTop 3 genres:")
print(genre_table.head(3)[["genre", "good_percent"]].to_string(index=False))

print("\nBottom 3 genres:")
print(genre_table.tail(3)[["genre", "good_percent"]].to_string(index=False))

# note: a movie can have several genres, so the percentages do not add up to 100%

# Dataset: Source and License

| | |
|---|---|
| Name | TMDB 5000 Movie Dataset (`tmdb_5000_movies.csv`) |
| Source URL | https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata |
| Publisher | The Movie Database (TMDb), on Kaggle |
| Access date | November 2026 (the file was added to this repository on 17 November 2026) |
| License | Kaggle lists it as "Other (specified in description)". The description says the data comes from the TMDb API under TMDb's terms of use. We use it only for this course project and credit TMDb as the source. |

If the file cannot be shared again, download `tmdb_5000_movies.csv` from the link above and put it in this `data` folder.

## File format

The copy in this folder uses `;` between columns and `latin-1` encoding:

```python
pd.read_csv("data/tmdb_5000_movies.csv", sep=";", encoding="latin-1")
```

It has 4,806 rows and 20 columns. 3 of the rows are broken (their values are shifted into the wrong columns) and are removed while cleaning.

## What one row is

One row = one movie.

## Attributes used

| Column | What it is | Unit / type |
|---|---|---|
| `budget` | How much the movie cost to make | US dollars (numerical) |
| `revenue` | How much the movie made at the box office | US dollars (numerical) |
| `vote_average` | The average rating from TMDB users | 0 to 10 (numerical) |
| `vote_count` | How many users rated the movie | Number of votes (numerical) |
| `runtime` | How long the movie is | Minutes (numerical) |
| `release_date` | When the movie came out (the month is taken from it) | Date (YYYY-MM-DD) |
| `genres` | The movie's genres, as JSON text such as `[{"id": 18, "name": "Drama"}]` | Text (categorical) |
| `status` | Released, Rumored or Post Production | Text (categorical) |
| `title`, `id` | The movie's name and TMDB id | Text / whole number |

A budget, revenue or runtime of 0 means the value is unknown, so these values are treated as missing.

The data has no personal information about individuals.

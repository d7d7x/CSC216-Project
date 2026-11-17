# Owner: Person 1
# Task: Data cleaning + data overview (EDA)
# Output: data/movies_clean.csv

import pandas as pd

df = pd.read_csv('data/tmdb_5000_movies.csv', sep=';', encoding='latin-1')

# TODO: cleaning steps (see docs/Project_Work_Split.pdf)

# df.to_csv('data/movies_clean.csv', index=False)

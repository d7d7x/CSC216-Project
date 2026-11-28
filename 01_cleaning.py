import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# ================= 1 read the file =================

# the file is in bytes form so i need to use encoding to make it in letters form
df = pd.read_csv("data/tmdb_5000_movies.csv", sep=";", encoding="latin-1")


# ================= 2 convert to the correct types =================

# converting to the correct data
cols = ["budget", "id", "popularity", "revenue", "runtime", "vote_average", "vote_count"]
df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")
df["release_date"] = pd.to_datetime(df["release_date"], format="%Y-%m-%d", errors="coerce")


# ================= 3 check missing values =================

# what i will do is check if the data is correct or not
# first is there any missing values ?
print(df[["budget", "id", "popularity", "revenue", "runtime", "vote_average", "vote_count", "release_date"]].isna().sum())

# output:
# budget          3
# id              3
# popularity      4
# revenue         6
# runtime         7
# vote_average    5
# vote_count      6
# release_date    7
# so yse, there is NaN and we need to deal with it
# i have to delete them (drop them)


# ================= 4 keep only released movies =================

# i need to keep only the released movies
df = df[df["status"] == "Released"]


# ================= 5 remove duplicate ids =================

# the id must be unique
df = df.drop_duplicates(subset=["id"])


# ================= 6 check the ranges =================

print(((df["vote_average"] < 0) | (df["vote_average"] > 10)).sum())
# output: 0

print((df[["budget", "revenue", "runtime"]] < 0).sum())
# output all 0 (no negatives)


# ================= 7 Deal with zeros and drop missing rows =================

print((df[["budget", "revenue", "runtime"]] == 0).sum())

# output:
# budget     1030
# revenue    1417
# runtime      34
# i need to deal with the zeros

cols_zero = ["budget", "revenue", "runtime"]
df[cols_zero] = df[cols_zero].replace(0, np.nan)
df = df.dropna(subset=cols + ["release_date"])

# id and vote_count are whole numbers, so remove the .0 (19995.0 -> 19995)
df[["id", "vote_count"]] = df[["id", "vote_count"]].astype(int)


# ================= 8 Check the dates =================

print(df["release_date"].min(), df["release_date"].max())
# output: 1916-09-04 00:00:00 2016-09-09 00:00:00 (all good)


# ================= 9 Keep movies with enough votes =================

# if a movie had 2 vote and both are 10/10 he will be the top 1, so it's unfair
df = df[df["vote_count"] >= 200]


# ================= 10 Save and verify =================

df.to_csv("data/movies_clean.csv", index=False)
print(pd.read_csv("data/movies_clean.csv").shape == df.shape)

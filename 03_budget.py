# Owner: Yazan Alhoshan
# Question (main): Does a higher budget necessarily mean a better movie?
#
# This file reads the cleaned data (made by 01_cleaning.py)
# and runs on its own and does NOT change movies_clean.csv

import os
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# Step 0: Settings (team agreements)
# ---------------------------------------------------------
GOOD_RATING = 7        # "Good" movie: vote_average of 7 or higher
WEAK_RATING = 6        # "Weak" movie: vote_average below 6
MIN_BUDGET = 1_000_000 # Valid budget: $1 million or more

OUTPUT_FOLDER = "outputs"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ---------------------------------------------------------
# Step 1: Load the cleaned data
# ---------------------------------------------------------
movies = pd.read_csv("data/movies_clean.csv")
print("Movies in the cleaned file:", len(movies))

# ---------------------------------------------------------
# Step 2: Keep only movies with a valid budget
# (this filter stays inside this file only)
# ---------------------------------------------------------
budget_movies = movies[movies["budget"] >= MIN_BUDGET].copy()
removed_count = len(movies) - len(budget_movies)
print("Movies removed (budget below $1M):", removed_count)
print("Movies used in this question:", len(budget_movies))

# Budget in millions so numbers are easy to read in tables and charts
budget_movies["budget_million"] = budget_movies["budget"] / 1_000_000

# Mark each movie as good or weak (True / False)
budget_movies["is_good"] = budget_movies["vote_average"] >= GOOD_RATING
budget_movies["is_weak"] = budget_movies["vote_average"] < WEAK_RATING

# ---------------------------------------------------------
# Step 3: Split budgets into ranges with pd.cut
# right=False means each range includes its left edge
# for example a $10M movie goes into "10-30M" not "Under 10M"
# ---------------------------------------------------------
range_edges = [1, 10, 30, 60, 100, 150, float("inf")]
range_names = ["Under 10M", "10-30M", "30-60M", "60-100M", "100-150M", "150M+"]

budget_movies["budget_range"] = pd.cut(
    budget_movies["budget_million"],
    bins=range_edges,
    labels=range_names,
    right=False,
)

# ---------------------------------------------------------
# Step 4: For each range -> number of movies % good % weak
# The mean of a True/False column is the share of True values
# so multiplying by 100 gives a percentage
# ---------------------------------------------------------
range_table = budget_movies.groupby("budget_range", observed=False).agg(
    movie_count=("title", "count"),
    good_percent=("is_good", "mean"),
    weak_percent=("is_weak", "mean"),
)
range_table["good_percent"] = (range_table["good_percent"] * 100).round(1)
range_table["weak_percent"] = (range_table["weak_percent"] * 100).round(1)

print("\nGood and weak movies per budget range:")
print(range_table)

# ---------------------------------------------------------
# Step 5: Chart 4 - % of good movies per budget range (bar chart)
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.bar(range_table.index.astype(str), range_table["good_percent"])
plt.title("Chart 4: Percentage of good movies (rating 7+) by budget range")
plt.xlabel("Budget range (Million $)")
plt.ylabel("Good movies (%)")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "chart4_good_by_budget.png"))
plt.show()

# ---------------------------------------------------------
# Step 6: Chart 5 - budget vs rating (scatter plot)
# ---------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.scatter(budget_movies["budget_million"], budget_movies["vote_average"], alpha=0.4)
plt.title("Chart 5: Budget vs. rating")
plt.xlabel("Budget (Million $)")
plt.ylabel("Average rating (out of 10)")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_FOLDER, "chart5_budget_vs_rating.png"))
plt.show()

# ---------------------------------------------------------
# Step 7: Correlation between budget and rating
# Close to +1 -> strong positive link close to 0 -> no link
# ---------------------------------------------------------
correlation = budget_movies["budget"].corr(budget_movies["vote_average"])
print("\nCorrelation between budget and rating:", round(correlation, 3))

# ---------------------------------------------------------
# Step 8: Counterexamples
# ---------------------------------------------------------
columns_to_show = ["title", "budget_million", "vote_average"]

weak_movies = budget_movies[budget_movies["is_weak"]]
expensive_weak = weak_movies.nlargest(5, "budget")[columns_to_show]
print("\n5 most expensive weak movies:")
print(expensive_weak.to_string(index=False))

good_movies = budget_movies[budget_movies["is_good"]]
cheap_good = good_movies.nsmallest(5, "budget")[columns_to_show]
print("\n5 cheapest good movies:")
print(cheap_good.to_string(index=False))


# Answer to the Question: no a higher budget does not mean a better movie
# Under $10M has the highest share of good movies (38.2%) and the share drops
# to about 17% for $60M-150M The correlation between budget and rating is
# almost zero (-0.053) and expensive weak movies (for example Superman Returns $270M)
# and cheap good movies (for example Rocky $1M) show that budget alone does not decide quality

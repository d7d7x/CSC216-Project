# Owner: Person 3
# main.py: the code of the whole project in one module.
# The notebook (analysis.ipynb) imports this file and calls its functions and classes.
# Running "python main.py" runs every step in order.
#
# The steps follow our team files:
#   01_cleaning.py -> load_raw_data(), clean_data()
#   02_month.py    -> MonthAnalysis
#   03_budget.py   -> BudgetAnalysis
#   04_genre.py    -> GenreAnalysis

import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# team agreements (settings) :

RAW_FILE = "data/tmdb_5000_movies.csv"
CLEAN_FILE = "outputs/cleaned_data.csv"
FIGURE_FOLDER = "outputs/figures"

GOOD_RATING = 7          # "good" movie: vote_average of 7 or higher
WEAK_RATING = 6          # "weak" movie: vote_average below 6
MIN_VOTES = 50           # only movies with 50 or more votes
MIN_BUDGET = 1_000_000   # valid budget: $1 million or more
MIN_REVENUE = 1_000      # valid revenue: $1,000 or more
MIN_GENRE_MOVIES = 50    # a genre needs 50 movies to be compared

# columns the program needs; a set makes the "is anything missing?" check easy
REQUIRED_COLUMNS = {"budget", "id", "popularity", "revenue", "runtime", "vote_average",
                    "vote_count", "release_date", "status", "title", "genres"}

NUMBER_COLUMNS = ["budget", "id", "popularity", "revenue", "runtime", "vote_average", "vote_count"]

# the genre list agreed in the work split
GENRE_LIST = ["Drama", "Comedy", "Action", "Horror", "Romance", "Thriller", "Crime",
              "Adventure", "Science Fiction", "Family", "Fantasy", "Animation",
              "Mystery", "History", "War", "Western", "Music"]

# budget ranges (in million $) used by the budget question
BUDGET_EDGES = [1, 10, 30, 60, 100, 150, float("inf")]
BUDGET_NAMES = ["Under 10M", "10-30M", "30-60M", "60-100M", "100-150M", "150M+"]

# the same size and colors for every chart (a dictionary of settings)
CHART_STYLE = {"size": (10, 6), "main_color": "steelblue", "second_color": "darkorange"}


# 1) loading and checking :

def load_raw_data(path=RAW_FILE):
    """Read the raw TMDB file and return it as a DataFrame.
    The file uses ';' between columns and latin-1 encoding."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"The data file '{path}' was not found. "
                                "Put tmdb_5000_movies.csv inside the data folder.")
    data = pd.read_csv(path, sep=";", encoding="latin-1")
    check_required_columns(data)
    return data


def check_required_columns(data, required=REQUIRED_COLUMNS):
    """Stop with a clear message if a column the program needs is missing.
    Returns the set of missing columns (empty when everything is there)."""
    missing = set(required) - set(data.columns)
    if missing:
        raise ValueError(f"These required columns are missing: {sorted(missing)}")
    return missing


def data_quality_report(data):
    """Return one table with the type, missing values and number of
    invalid (non-numeric) values of each needed column."""
    rows = []
    for column in sorted(REQUIRED_COLUMNS):
        row = {"column": column,
               "type": str(data[column].dtype),
               "missing": int(data[column].isna().sum())}
        if column in NUMBER_COLUMNS:
            # a value that is there but cannot be turned into a number is invalid
            as_number = pd.to_numeric(data[column], errors="coerce")
            row["invalid_numbers"] = int((as_number.isna() & data[column].notna()).sum())
        rows.append(row)
    return pd.DataFrame(rows)


# 2) cleaning (the same steps as 01_cleaning.py) :

def clean_data(raw):
    """Clean the raw data. Returns the clean DataFrame and a log table that
    shows how many rows each step removed and why."""
    data = raw.copy()
    log = []   # a list of dictionaries, one per step

    def add_step(step, reason, before):
        log.append({"step": step, "reason": reason, "rows_before": before,
                    "rows_after": len(data), "rows_removed": before - len(data)})

    # convert to the correct types (text that is not a number becomes NaN)
    data[NUMBER_COLUMNS] = data[NUMBER_COLUMNS].apply(pd.to_numeric, errors="coerce")
    data["release_date"] = pd.to_datetime(data["release_date"], format="%Y-%m-%d", errors="coerce")

    before = len(data)
    data = data[data["status"] == "Released"]
    add_step("keep released movies", "rumored / post-production movies have no results yet", before)

    before = len(data)
    data = data.drop_duplicates(subset=["id"])
    add_step("remove duplicate ids", "each movie id must appear once", before)

    # 0 budget, revenue or runtime means the value is missing, not really zero
    before = len(data)
    zero_columns = ["budget", "revenue", "runtime"]
    data[zero_columns] = data[zero_columns].replace(0, np.nan)
    data = data.dropna(subset=NUMBER_COLUMNS + ["release_date"])
    add_step("drop missing and zero values", "broken rows and 0 = unknown budget/revenue/runtime", before)

    data[["id", "vote_count"]] = data[["id", "vote_count"]].astype(int)

    before = len(data)
    data = data[data["vote_count"] >= MIN_VOTES]
    add_step(f"keep movies with {MIN_VOTES}+ votes", "a rating from a few votes is not fair", before)

    return data.reset_index(drop=True), pd.DataFrame(log)


def add_new_columns(data):
    """Add the derived columns used by the questions and return a new DataFrame."""
    data = data.copy()
    data["release_date"] = pd.to_datetime(data["release_date"])
    data["month"] = data["release_date"].dt.month
    data["budget_million"] = data["budget"] / 1_000_000
    data["revenue_million"] = data["revenue"] / 1_000_000
    data["is_good"] = data["vote_average"] >= GOOD_RATING
    data["is_weak"] = data["vote_average"] < WEAK_RATING
    return data


def save_clean_data(data, path=CLEAN_FILE):
    """Save the clean data as CSV and return the path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data.to_csv(path, index=False)
    return path


def keep_rows(data, mask, description):
    """Filter the data and stop with a clear message if nothing is left."""
    result = data[mask]
    if result.empty:
        raise ValueError(f"No movies left after the filter: {description}")
    return result


def save_figure(fig, file_name):
    """Save a chart inside outputs/figures and return its path."""
    os.makedirs(FIGURE_FOLDER, exist_ok=True)
    path = os.path.join(FIGURE_FOLDER, file_name)
    fig.savefig(path, dpi=120)
    return path


# 3) classes: one base class and one child class per question :

class MovieAnalysis:
    """Base class. It holds what every question shares: a title, the
    run() method, and the result of the last run."""

    def __init__(self, title, figure_name):
        self.title = title
        self.figure_name = figure_name
        self.result = None

    def run(self, data):
        """The same steps for every question: compute the result, then draw it.
        Python looks at the object's class to choose which compute() and
        plot() to call (polymorphism)."""
        if data.empty:
            raise ValueError(f"{self.title}: the data is empty")
        self.result = self.compute(data)
        fig = self.plot(self.result)
        save_figure(fig, self.figure_name)
        return self.result

    def compute(self, data):
        raise NotImplementedError("Each question must write its own compute()")

    def plot(self, result):
        raise NotImplementedError("Each question must write its own plot()")


class BudgetAnalysis(MovieAnalysis):
    """Main question: does a higher budget necessarily mean a better movie?"""

    def compute(self, data):
        movies = keep_rows(data, data["budget"] >= MIN_BUDGET, "budget of $1M or more").copy()
        movies["budget_range"] = pd.cut(movies["budget_million"], bins=BUDGET_EDGES,
                                        labels=BUDGET_NAMES, right=False)
        table = movies.groupby("budget_range", observed=False).agg(
            movie_count=("title", "count"),
            good_percent=("is_good", "mean"),
            weak_percent=("is_weak", "mean"),
        )
        table[["good_percent", "weak_percent"]] = (table[["good_percent", "weak_percent"]] * 100).round(1)
        self.movies = movies   # kept for the scatter plot and the examples
        self.correlation = round(movies["budget"].corr(movies["vote_average"]), 3)
        return table

    def plot(self, table):
        fig, ax = plt.subplots(figsize=CHART_STYLE["size"])
        ax.bar(table.index.astype(str), table["good_percent"], color=CHART_STYLE["main_color"])
        ax.set(title="Percentage of good movies (rating 7+) by budget range",
               xlabel="Budget range (Million $)", ylabel="Good movies (%)")
        fig.tight_layout()
        return fig

    def counterexamples(self, count=5):
        """The most expensive weak movies and the cheapest good movies."""
        columns = ["title", "budget_million", "vote_average"]
        expensive_weak = self.movies[self.movies["is_weak"]].nlargest(count, "budget")[columns]
        cheap_good = self.movies[self.movies["is_good"]].nsmallest(count, "budget")[columns]
        return expensive_weak, cheap_good


class MonthAnalysis(MovieAnalysis):
    """Sub-question 1: does a movie's release month affect its revenue?"""

    def compute(self, data):
        movies = keep_rows(data, data["revenue"] >= MIN_REVENUE, "revenue of $1,000 or more")
        table = movies.groupby("month").agg(
            median_revenue=("revenue_million", "median"),
            average_budget=("budget_million", "mean"),
            movie_count=("title", "count"),
        ).round(1)
        return table

    def plot(self, table):
        # two panels: revenue (the question) and budget (a possible reason)
        fig, (top, bottom) = plt.subplots(2, 1, figsize=CHART_STYLE["size"], sharex=True)
        top.bar(table.index, table["median_revenue"], color=CHART_STYLE["main_color"])
        top.set(title="Median revenue and average budget by release month",
                ylabel="Median revenue (Million $)")
        bottom.plot(table.index, table["average_budget"], marker="o", color=CHART_STYLE["second_color"])
        bottom.set(xlabel="Release month (1 = Jan, 12 = Dec)", ylabel="Average budget (Million $)",
                   xticks=range(1, 13))
        fig.tight_layout()
        return fig


class GenreAnalysis(MovieAnalysis):
    """Sub-question 2: which genre increases the chance that audiences like a movie?"""

    def compute(self, data):
        movies = keep_rows(data, data["genres"] != "[]", "at least one genre")
        rows = []
        for genre in GENRE_LIST:
            has_genre = movies["genres"].str.contains('"' + genre + '"', regex=False)
            genre_movies = movies[has_genre]
            if genre_movies.empty:
                continue   # skip a genre that does not appear at all
            rows.append({"genre": genre,
                         "movie_count": len(genre_movies),
                         "good_percent": round(genre_movies["is_good"].mean() * 100, 1),
                         "average_rating": round(genre_movies["vote_average"].mean(), 2)})
        table = pd.DataFrame(rows)
        self.small_genres = table[table["movie_count"] < MIN_GENRE_MOVIES]["genre"].tolist()
        table = table[table["movie_count"] >= MIN_GENRE_MOVIES]
        return table.sort_values("good_percent", ascending=False).set_index("genre")

    def plot(self, table):
        fig, ax = plt.subplots(figsize=CHART_STYLE["size"])
        sns.barplot(x=table["good_percent"], y=table.index, color=CHART_STYLE["main_color"], ax=ax)
        ax.set(title="Percentage of good movies (rating 7+) by genre",
               xlabel="Good movies (%)", ylabel="Genre")
        fig.tight_layout()
        return fig


# 4) charts that are not part of one question :

def plot_rating_distribution(data):
    """Histogram of the ratings (a numerical distribution), made with seaborn."""
    fig, ax = plt.subplots(figsize=CHART_STYLE["size"])
    sns.histplot(data["vote_average"], bins=30, color=CHART_STYLE["main_color"], ax=ax)
    ax.axvline(GOOD_RATING, color=CHART_STYLE["second_color"], linestyle="--", label="Good line (7)")
    ax.set(title="Distribution of movie ratings", xlabel="Average rating (out of 10)",
           ylabel="Number of movies")
    ax.legend()
    fig.tight_layout()
    save_figure(fig, "fig1_rating_distribution.png")
    return fig


def plot_budget_vs_rating(movies):
    """Scatter plot of budget against rating, made with seaborn."""
    fig, ax = plt.subplots(figsize=CHART_STYLE["size"])
    sns.scatterplot(x=movies["budget_million"], y=movies["vote_average"], alpha=0.4,
                    color=CHART_STYLE["main_color"], ax=ax)
    ax.set(title="Budget vs. rating", xlabel="Budget (Million $)", ylabel="Average rating (out of 10)")
    fig.tight_layout()
    save_figure(fig, "fig3_budget_vs_rating.png")
    return fig


# 5) NumPy: 2D array, vectorized calculations and a matrix operation :

MATRIX_COLUMNS = ["budget_million", "runtime", "vote_count", "vote_average"]


def make_numeric_array(movies, columns=MATRIX_COLUMNS):
    """Return a 2D NumPy array: one row per movie, one column per attribute."""
    array = movies[columns].to_numpy(dtype=float)
    if np.isnan(array).any():
        raise ValueError("The array has missing values; clean the data first")
    return array


def column_summary(array, columns=MATRIX_COLUMNS):
    """Vectorized mean and standard deviation of every column (axis=0)."""
    return pd.DataFrame({"mean": array.mean(axis=0), "std": array.std(axis=0)},
                        index=columns).round(2)


def standardize(array):
    """Vectorized z-scores: (value - column mean) / column std.
    A column with std 0 (constant) would divide by zero, so it is rejected."""
    std = array.std(axis=0)
    if (std == 0).any():
        raise ValueError("A column is constant, so it cannot be standardized")
    return (array - array.mean(axis=0)) / std


def correlation_matrix(array, columns=MATRIX_COLUMNS):
    """Correlation between every pair of columns (np.corrcoef)."""
    if (array.std(axis=0) == 0).any():
        raise ValueError("A column is constant, so its correlation is not defined")
    return pd.DataFrame(np.corrcoef(array, rowvar=False), index=columns, columns=columns).round(3)


def rating_coefficients(z):
    """Matrix operation from the proposal: b = solve(X.T @ X, X.T @ y).
    z is the standardized array; the last column (rating) is y and the other
    columns plus a column of ones (the intercept) form X.
    Returns X, y and b."""
    y = z[:, -1]
    X = np.column_stack([np.ones(len(z)), z[:, :-1]])
    b = np.linalg.solve(X.T @ X, X.T @ y)
    return X, y, b


def plot_correlation_heatmap(corr):
    """Heatmap of the correlation matrix, made with seaborn."""
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, ax=ax)
    ax.set_title("Correlation between budget, runtime, votes and rating")
    fig.tight_layout()
    save_figure(fig, "fig6_correlation_heatmap.png")
    return fig


# 6) one file with all the results :

def build_summary(budget_table, month_table, genre_table, coefficients):
    """Join the result tables into one long table: question, group, measure, value."""
    parts = []
    for question, table in [("budget", budget_table), ("month", month_table), ("genre", genre_table)]:
        long_table = table.reset_index().melt(id_vars=table.index.name or "index",
                                              var_name="measure", value_name="value")
        long_table = long_table.rename(columns={table.index.name or "index": "group"})
        long_table.insert(0, "question", question)
        parts.append(long_table)
    parts.append(pd.DataFrame({"question": "numpy", "group": list(coefficients.keys()),
                               "measure": "standardized_coefficient",
                               "value": list(coefficients.values())}))
    summary = pd.concat(parts, ignore_index=True)
    summary["group"] = summary["group"].astype(str)
    return summary


# run everything in order (only when we run "python main.py", not when the notebook imports it) :

if __name__ == "__main__":
    plt.switch_backend("Agg")   # save the charts to files without opening windows

    # load and clean
    raw = load_raw_data()
    clean, cleaning_log = clean_data(raw)
    print("Rows before cleaning:", len(raw), "| after cleaning:", len(clean))
    print(cleaning_log.to_string(index=False))

    movies = add_new_columns(clean)
    print("Clean data saved to:", save_clean_data(clean))
    plot_rating_distribution(movies)

    # the three questions (polymorphism: the same run() call for every object)
    analyses = [
        BudgetAnalysis("Main question: budget and quality", "fig2_good_by_budget.png"),
        MonthAnalysis("Sub-question 1: release month and revenue", "fig4_revenue_by_month.png"),
        GenreAnalysis("Sub-question 2: genre and good ratings", "fig5_good_by_genre.png"),
    ]
    results = {}
    for analysis in analyses:
        results[analysis.title] = analysis.run(movies)
        print("\n" + analysis.title)
        print(results[analysis.title])

    budget = analyses[0]
    print("\nCorrelation between budget and rating:", budget.correlation)
    plot_budget_vs_rating(budget.movies)

    # NumPy part
    array = make_numeric_array(budget.movies)
    z = standardize(array)
    X, y, b = rating_coefficients(z)
    coefficients = dict(zip(["intercept"] + MATRIX_COLUMNS[:-1], [round(float(value), 3) for value in b]))
    print("\nArray shape:", array.shape, "| X:", X.shape, "| y:", y.shape, "| b:", b.shape)
    print("Standardized coefficients:", coefficients)
    plot_correlation_heatmap(correlation_matrix(array))

    # save the summary
    summary = build_summary(*results.values(), coefficients)
    summary.to_csv("outputs/summary_results.csv", index=False)
    print("\nSummary saved to outputs/summary_results.csv")
    plt.close("all")

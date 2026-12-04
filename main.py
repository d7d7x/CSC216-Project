# Owner: Person 3
# Runs the whole project in order: load, clean, the three questions,
# the NumPy part, and saves the clean data, figures and summary.
# (analysis.ipynb runs the same steps with explanations.)

import matplotlib
matplotlib.use("Agg")   # save the charts to files without opening windows
import matplotlib.pyplot as plt

import analysis_tasks as at


# load and clean :

raw = at.load_raw_data()
clean, cleaning_log = at.clean_data(raw)
print("Rows before cleaning:", len(raw), "| after cleaning:", len(clean))
print(cleaning_log.to_string(index=False))

movies = at.add_new_columns(clean)
print("Clean data saved to:", at.save_clean_data(clean))
at.plot_rating_distribution(movies)


# the three questions (polymorphism: the same run() call for every object) :

analyses = [
    at.BudgetAnalysis("Main question: budget and quality", "fig2_good_by_budget.png"),
    at.MonthAnalysis("Sub-question 1: release month and revenue", "fig4_revenue_by_month.png"),
    at.GenreAnalysis("Sub-question 2: genre and good ratings", "fig5_good_by_genre.png"),
]
results = {}
for analysis in analyses:
    results[analysis.title] = analysis.run(movies)
    print("\n" + analysis.title)
    print(results[analysis.title])

budget = analyses[0]
print("\nCorrelation between budget and rating:", budget.correlation)
at.plot_budget_vs_rating(budget.movies)


# NumPy part :

array = at.make_numeric_array(budget.movies)
z = at.standardize(array)
X, y, b = at.rating_coefficients(z)
coefficients = dict(zip(["intercept"] + at.MATRIX_COLUMNS[:-1], [round(float(value), 3) for value in b]))
print("\nArray shape:", array.shape, "| X:", X.shape, "| y:", y.shape, "| b:", b.shape)
print("Standardized coefficients:", coefficients)
at.plot_correlation_heatmap(at.correlation_matrix(array))


# save the summary :

summary = at.build_summary(*results.values(), coefficients)
summary.to_csv("outputs/summary_results.csv", index=False)
print("\nSummary saved to outputs/summary_results.csv")
plt.close("all")

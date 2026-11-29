# Owner: Person 1 (Abdulrahman Aldawood)
# Question: Does a movie's release month affect its revenue?

# my thinking process: see each month revenue, then see the top why there are the top
#see if they got anything my them the top instead the month
import pandas as pd
import matplotlib.pyplot as plt
# ================= 1 read the clean file =================
cln = pd.read_csv("data/movies_clean.csv")
cln["release_date"] = pd.to_datetime(cln["release_date"])
print("total movies loaded:", len(cln))

# ================= 2 filter and create columns =================
cln = cln[cln["revenue"] >= 50000]
print("movies with real revenue:", len(cln))

cln["month"] = cln["release_date"].dt.month #extract month (1-12)
cln["revenue_million"] = cln["revenue"] / 1000000
cln["budget_million"] = cln["budget"] / 1000000

# Owner: Person 1 (Abdulrahman Aldawood)
# Question 1: Does a movie's release month affect its revenue?

import pandas as pd
import matplotlib.pyplot as plt


# ================= 1 read the clean file =================

df = pd.read_csv("data/movies_clean.csv")
df["release_date"] = pd.to_datetime(df["release_date"])
print("Total movies loaded:", len(df))


# ================= 2 filter and create columns =================

# keep movies with revenue of $1,000 or more
df = df[df["revenue"] >= 1000]
print("Movies with real revenue:", len(df))

# extract month (1-12) and convert money to millions
df["month"] = df["release_date"].dt.month
df["revenue_million"] = df["revenue"] / 1000000
df["budget_million"] = df["budget"] / 1000000


# ================= 3 group by month =================

# median revenue avoids skew from a few giant blockbusters
median_revenue = df.groupby("month")["revenue_million"].median() # the middle revenue in each month
average_budget = df.groupby("month")["budget_million"].mean() # the average budget in each month
number_of_movies = df.groupby("month")["title"].count() #how many movie in each month

print("\nMedian revenue (Million $):")
print(median_revenue.round(1))

print("\nAverage budget (Million $):")
print(average_budget.round(1))

print("\nNumber of movies:")
print(number_of_movies)


# ================= 4 Chart 2: median revenue bar chart =================

fig, ax = plt.subplots()
median_revenue.plot.bar(ax=ax, rot=0, color="seagreen")
ax.set(title="Chart 2: Median revenue by release month",
       xlabel="Release month (1 = Jan, 12 = Dec)",
       ylabel="Median revenue (Million $)")
fig.tight_layout()
fig.savefig("outputs/chart2_revenue_by_month.png")
plt.show()


# ================= 5 Chart 3: average budget line chart =================

fig, ax = plt.subplots()
average_budget.plot(ax=ax, kind="line", marker="o", color="darkorange")
ax.set(title="Chart 3: Average budget by release month",
       xlabel="Release month (1 = Jan, 12 = Dec)",
       ylabel="Average budget (Million $)")
fig.tight_layout()
fig.savefig("outputs/chart3_budget_by_month.png")
plt.show()


# ================= 6 best 3 and worst 3 months =================

sorted_months = median_revenue.sort_values(ascending=False)

print("\nBest 3 months:")
print(sorted_months.head(3).round(1))

print("\nWorst 3 months:")
print(sorted_months.tail(3).round(1))


# Answer to the Question: yes, the release month affects revenue
# Best: May ($175M), June ($159M), Nov ($141M). Worst: Sept ($47M), Jan ($61M), Oct ($67M).
# but the best months also have the biggest budgets (Chart 3),
# so part of it is that studios release their big movies in summer and the holidays
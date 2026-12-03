# CSC216 Project: TMDB Movies Analysis

A data analysis of the TMDB 5000 movies dataset using pandas and matplotlib.

## Research Questions

1. **Main:** Does a higher budget necessarily mean a better movie?
2. **Sub-question 1:** Does a movie's release month affect its revenue?
3. **Sub-question 2:** Which genre increases the chance that audiences like a movie?

## Work Split

| File | Owner | Task |
|---|---|---|
| `01_cleaning.py` | Person 1 | Data cleaning and overview (EDA), produces `data/movies_clean.csv` |
| `02_month.py` | Person 1 | Release month question |
| `03_budget.py` | Yazan Alhoshan | Main budget question |
| `04_genre.py` | Person 3 | Genre question |
| `main.py` | Person 3 | Runs the whole project in order |

Full details and team agreements: [`docs/Project_Work_Split.pdf`](docs/Project_Work_Split.pdf)

## How to Run

```bash
pip install pandas matplotlib
python 01_cleaning.py
python main.py
```

Run `01_cleaning.py` first: every other file reads `data/movies_clean.csv`, which it creates.

## Team Agreements (Summary)

- "Good" movie: `vote_average` of 7 or higher. "Weak" movie: below 6.
- Only movies with 50 or more votes.
- Valid budget: $1 million or more. Valid revenue: $1,000 or more.
- Nobody edits `movies_clean.csv`; each question's filters stay inside its own file.
- Every chart has a title, axis labels and units (Million $).

## Data Notes

`data/tmdb_5000_movies.csv` is not a standard CSV. Load it with:

```python
pd.read_csv('data/tmdb_5000_movies.csv', sep=';', encoding='latin-1')
```

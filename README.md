# CSC216 Project: Does Money Make a Good Movie?

A data analysis of the TMDB 5000 movies dataset using pandas, NumPy, Matplotlib and Seaborn.

**Team:** Abdulrahman Aldawood (446102850), Yazeed Mubarak Aljaraisi (446103448), Yazan Mohammed Al Hoshan (445107489)

**Decision-maker:** movie producers and investors, who decide how much to spend on a movie, when to release it and which genre to pick.

## Research Questions

1. **Main:** Does a higher budget necessarily mean a better movie?
2. **Sub-question 1:** Does a movie's release month affect its revenue?
3. **Sub-question 2:** Which genre increases the chance that audiences like a movie?

## How to Run

Tested with **Python 3.12.5**, pandas 3.1.1, NumPy 2.5.1, Matplotlib 3.10.5 and Seaborn 0.13.2 (see `requirements.txt`).

```bash
pip install -r requirements.txt
jupyter notebook analysis.ipynb
```

In Jupyter choose **Kernel > Restart Kernel and Run All Cells**. Run it from this folder: all paths are relative.

The same analysis also runs without Jupyter:

```bash
python main.py
```

Each team member's file runs on its own too (run `01_cleaning.py` first, because the others read `data/movies_clean.csv`):

```bash
python 01_cleaning.py
python 02_month.py
python 03_budget.py
python 04_genre.py
```

## File Organization

| Path | What it is |
|---|---|
| `analysis.ipynb` | The main notebook: from loading the data to the conclusions |
| `analysis_tasks.py` | Reusable module: loading, checks, cleaning, the classes for the three questions, NumPy and charts |
| `main.py` | Runs the whole analysis in order without Jupyter |
| `01_cleaning.py` - `04_genre.py` | Each member's own script for their part (see Work Split) |
| `requirements.txt` | Libraries and versions |
| `data/tmdb_5000_movies.csv` | Raw data (the brief's `raw.csv`) |
| `data/source_and_license.md` | Dataset source, license, what one row is, attributes and units |
| `data/movies_clean.csv` | Clean file shared by the team scripts (made by `01_cleaning.py`) |
| `outputs/cleaned_data.csv` | Clean data saved by the notebook / `main.py` (same rows as `movies_clean.csv`) |
| `outputs/summary_results.csv` | All result tables in one file: question, group, measure, value |
| `outputs/figures/` | The six figures used in the notebook and report |
| `outputs/chart*.png` | Charts saved by the individual scripts `02`-`04` |
| `report.pdf` | The project report |
| `contribution_and_ai_log.md` | Who did what, and how AI tools were used |
| `docs/` | Team work split and the report source (`report.html`) |

The raw and clean data use the folder layout above instead of the brief's `data/raw.csv` and `outputs/cleaned_data.csv` only; the content is the same.

## Work Split

| File | Owner | Task |
|---|---|---|
| `01_cleaning.py` | Person 1 | Data cleaning and overview (EDA), produces `data/movies_clean.csv` |
| `02_month.py` | Person 1 | Release month question |
| `03_budget.py` | Person 2 | Main budget question |
| `04_genre.py` | Person 3 | Genre question |
| `main.py` | Person 3 | Runs the whole project in order |

Full details and team agreements: [`docs/Project_Work_Split.pdf`](docs/Project_Work_Split.pdf)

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

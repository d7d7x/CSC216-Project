# Contribution and AI Log

> **Team: check and complete every line marked [TO CONFIRM] before submitting.**
> The brief says each student must document their own contribution accurately.

## Contributions

| Member | Implemented work | Reviewed work |
|---|---|---|
| Abdulrahman Aldawood (446102850), Person 1 | `01_cleaning.py` (loading, type conversion, checks, cleaning, `movies_clean.csv`), `02_month.py` (release month question, charts 2-3) | [TO CONFIRM] |
| Yazan Mohammed Al Hoshan (445107489), Person 2 | `03_budget.py` (main budget question, charts 4-5, counterexamples, conclusion) | [TO CONFIRM] |
| Yazeed Mubarak Aljaraisi (446103448), Person 3 | `04_genre.py`, `main.py`, `analysis_tasks.py`, `analysis.ipynb` and the final package, with AI help (see AI tool 2) | [TO CONFIRM] |

Report sections (from the work split): Person 1 dataset, cleaning, month question and limitations; Person 2 introduction, main question and conclusion; Person 3 genre question. [TO CONFIRM]

## AI Tools Used

### 1. Claude (Anthropic): budget analysis
| | |
|---|---|
| Used by | Yazan Mohammed Al Hoshan |
| Purpose | Help writing `03_budget.py` (GitHub shows the budget commits as co-authored with Claude) |
| Summary of output | [TO CONFIRM] |
| What the team changed | [TO CONFIRM] |
| How correctness was checked | [TO CONFIRM] |

### 2. Claude Code (Anthropic, model Claude Opus 5.5): review and final package
| | |
|---|---|
| Used by | [TO CONFIRM] |
| Purpose | Review the whole project against the brief, fix problems, and build the parts that were still missing |
| Summary of output | Found that `01_cleaning.py` kept movies with 200+ votes instead of the agreed 50, and that `02_month.py` had a leftover duplicate block; fixed both and updated the result notes in `02_month.py` and `03_budget.py`. Wrote `04_genre.py` from the work split, `analysis_tasks.py` (functions, the `MovieAnalysis` classes from the proposal, NumPy part, Seaborn charts), `main.py`, `analysis.ipynb`, `requirements.txt`, `README.md`, `data/source_and_license.md`, a first draft of `report.pdf` and this log. |
| What the team changed | [TO CONFIRM] |
| How correctness was checked | Ran every script and `main.py` with no errors; ran the notebook from a fresh kernel (all 25 cells, no errors) in a new environment made from `requirements.txt`; checked that the clean data from `analysis_tasks.py` is exactly the same as `01_cleaning.py`'s file (2,961 movies); checked that the notebook's numbers match the output of `02_month.py`, `03_budget.py` and `04_genre.py`. [TO CONFIRM: what the team checked by hand] |

If any other AI tool was used, add it here with the same four points.

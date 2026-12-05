# Trip Budget Optimizer

Given a total budget, this app picks the combination of activities that gives the **most enjoyment without going over budget**.

**Live demo:** https://trip-budget-optimizer-cheqgxszkbutcvoa7wsrho.streamlit.app

## How it works

This is the classic **0/1 knapsack problem**, solved with **dynamic programming**.

- Each activity has a **cost** and an **enjoyment score** (1 to 10).
- Each activity can be picked at most once.
- The algorithm builds a table of the best achievable enjoyment for every budget, and reuses earlier answers instead of trying every combination.
- It then traces back through the table to find which activities were chosen.

## Example

Budget: 2000

| Activity | Cost | Score |
|---|---|---|
| Beach day | 500 | 8 |
| Street food tour | 400 | 7 |
| Museum pass | 300 | 5 |
| City walking tour | 150 | 6 |

**Total enjoyment: 26 | Total cost: 1350**

## Tech stack

- **Python**
- **Streamlit** for the web interface
- **Dynamic programming** for the optimization

## Run it locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Project files

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `optimizer.py` | Knapsack DP logic |
| `requirements.txt` | Dependencies |

## What I learned

- Turning a DP problem (knapsack) into a usable tool
- Separating logic (`optimizer.py`) from the interface (`app.py`)
- Deploying a Python app on Streamlit Community Cloud

## Future improvements

- Let users add and remove their own activities
- Show the unused budget
- Add a time limit as a second constraint

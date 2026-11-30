# Helper functions for the Series recommender workshop.
# You do not need to edit this file.

import pandas as pd
import matplotlib.pyplot as plt


def plot_bars(results, title, axis_label):
    """Draws a horizontal bar chart. results is a pandas Series with names and numbers."""
    results = results.sort_values()          # smallest at the bottom, largest at the top
    plt.figure(figsize=(8, 0.5 * len(results) + 1))
    plt.barh(results.index, results.values, color="tab:purple")
    plt.xlabel(axis_label)
    plt.title(title)
    plt.show()


def check_similarity(function):
    """Tests the student's similarity function with three examples."""
    movies = ["A", "B", "C"]
    tests = [
        ([5, 4, 0], [5, 4, 3], 1.0, "Same taste"),
        ([5, 1, 0], [1, 5, 0], 0.0, "Completely different taste"),
        ([5, 3, 0], [3, 3, 0], 0.75, "Almost the same taste"),
    ]
    try:
        for mine, theirs, correct, description in tests:
            result = function(pd.Series(mine, index=movies), pd.Series(theirs, index=movies))
            if round(result, 2) != correct:
                print(f"Not quite. The test '{description}' gave {result}, but the correct answer is {correct}.")
                print("Check the difference and points lines and run the cell again.")
                return
        print("Correct! The function works.")
    except Exception:
        print("Something is still wrong. Did you replace all three dots (...)?")
        print("Ask an instructor for help if the problem does not go away.")

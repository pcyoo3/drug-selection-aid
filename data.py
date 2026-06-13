# data.py - handles loading the drug dataset

import os
import pandas as pd


def load_data(filename):
    """
    Loads the drug CSV file and returns it as a DataFrame.
    Raises an error if the file cant be found.
    """
    # figure out the folder this script is running from
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filepath = os.path.join(base_dir, filename)

    # make sure the file actually exists before trying to load it
    if not os.path.exists(filepath):
        raise FileNotFoundError(
            f"\n[Error] Cant find '{filename}' - make sure its in the same folder as this script.\n"
            f"Looking in: {filepath}"
        )

    # load the CSV into a pandas DataFrame
    df = pd.read_csv(filepath)

    # check for missing values in the main scoring columns
    for col in ["Effective", "EaseOfUse", "Satisfaction"]:
        missing = df[col].isna().sum()
        if missing > 0:
            print(f"  [Warning] {missing} missing value(s) in '{col}' - those rows will be skipped.")

    # remove rows where scoring data is missing so results stay accurate
    before = len(df)
    df = df.dropna(subset=["Effective", "EaseOfUse", "Satisfaction"])

    # tell the user if any rows were removed
    if len(df) < before:
        print(f"  {before - len(df)} row(s) removed due to missing data.\n")

    return df
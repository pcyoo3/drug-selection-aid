# filters.py - functions to filter the dataset by condition and drug type


def filter_by_condition(df, condition):
    """
    Returns only rows that match the selected condition.
    Comparison is case-insensitive so user input doesnt have to be exact.
    """
    # match condition regardless of case or extra spaces
    return df[df["Condition"].str.lower() == condition.strip().lower()]


def filter_by_form(df, form):
    """
    Filters drugs by type (like RX or OTC).
    If nothing is entered, just return everything.
    """
    # if user skips this filter, dont change anything
    if form.strip() == "":
        return df

    # match drug type in a case-insensitive way
    return df[df["Type"].str.lower() == form.strip().lower()]
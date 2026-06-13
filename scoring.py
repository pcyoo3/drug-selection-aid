# scoring.py - works out a score for each drug based on what the user cares about
# because the dataset has multiple rows per drug (one per review), we average
# the scores first so each drug only shows up once in the final ranking


def normalise_weights(weights):
    """
    Scales the weights so they add up to 1.0.
    This means only the balance between them matters, not the actual numbers.
    Raises an error if the user enters all zeros.
    """
    total = sum(weights.values())

    # cant score anything if all weights are zero
    if total == 0:
        raise ValueError(
            "\n[Error] All weights are zero - please give at least one factor a value above 0."
        )

    # divide each weight by the total so they all add up to 1
    normalised = {}
    for key in weights:
        normalised[key] = weights[key] / total

    return normalised


def extract_review_count(review_str):
    """
    Pulls the number out of a string like "994 Reviews" and returns it as an int.
    Returns 0 if something goes wrong.
    """
    try:
        # strip out the word Reviews and convert whats left to an integer
        number_only = str(review_str).replace("Reviews", "").strip()
        return int(number_only)
    except ValueError:
        # if it cant be converted just use 0
        return 0


def score_drug(row, weights):
    """
    Calculates the weighted score for one drug.
    Multiplies each performance score by its weight and adds them up.
    """
    effectiveness = row["Effective"] * weights["eff"]
    ease          = row["EaseOfUse"] * weights["ease"]
    satisfaction  = row["Satisfaction"] * weights["sat"]

    return effectiveness + ease + satisfaction


def rank_drugs(df, weights):
    """
    Scores all drugs in the filtered dataset and returns them ranked best first.
    Averages scores across multiple reviews so each drug only appears once.
    """
    # work on a copy so we dont change the original data
    df = df.copy()

    # convert "994 Reviews" strings to plain integers
    df["ReviewCount"] = df["Reviews"].apply(extract_review_count)

    # group by drug name and average the scores across all reviews
    # also keep the Indication and Information text for display later
    averaged = df.groupby("Drug", as_index=False).agg({
        "Effective":    "mean",
        "EaseOfUse":    "mean",
        "Satisfaction": "mean",
        "ReviewCount":  "sum",
        "Indication":   "first",
        "Information":  "first"
    })

    # calculate a score for each drug and store it in a new column
    scores = []
    for i in range(len(averaged)):
        row = averaged.iloc[i]
        scores.append(score_drug(row, weights))
    averaged["Score"] = scores

    # round to 2 decimal places so the output looks clean
    averaged["Effective"]    = averaged["Effective"].round(2)
    averaged["EaseOfUse"]    = averaged["EaseOfUse"].round(2)
    averaged["Satisfaction"] = averaged["Satisfaction"].round(2)

    # sort highest to lowest and reset the index
    averaged = averaged.sort_values("Score", ascending=False)
    averaged = averaged.reset_index(drop=True)

    return averaged
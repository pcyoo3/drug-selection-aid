# visualisation.py - displays the results as a horizontal bar chart
# horizontal layout works better here because drug names tend to be long
 
import matplotlib.pyplot as plt
 
 
def plot_results(df, top_n=5):
    """
    Shows a horizontal bar chart of the top N recommended drugs.
    The best scoring drug appears at the top.
    """
    # take the top N rows from the dataframe
    top = df.head(top_n).copy()
    
    # shorten long drug names to max 35 characters so they fit nicely on the chart
    top["Drug"] = top["Drug"].str.slice(0, 35)

    # reset the index so numbers dont appear next to drug names on the chart
    top = top.reset_index(drop=True)
    
    # reverse the order so the highest score appears at the top of the chart
    top = top.iloc[::-1]
 
    # create a figure and axis with a fixed size
    fig, ax = plt.subplots(figsize=(9, 5))
    
    # create horizontal bars using drug names and their scores
    bars = ax.barh(top["Drug"].values, top["Score"].values, color="steelblue", edgecolor="white")
 
    # loop through each bar and its corresponding score
    for bar, score in zip(bars, top["Score"].values):
        # place a text label inside each bar showing the score (formatted to 2 decimal places)
        ax.text(
            bar.get_width() - 0.05,  # position slightly inside the right end of the bar
            bar.get_y() + bar.get_height() / 2,  # vertically center the text in the bar
            f"{score:.2f}",  # format score to 2 decimal places
            va="center", ha="right",  # align text vertically centered and right-aligned
            color="white", fontweight="bold", fontsize=10  # styling for readability
        )
 
    # set the chart title with some styling and spacing
    ax.set_title(f"Top {top_n} Drug Recommendations", fontsize=13, fontweight="bold", pad=15)
    
    # label for the x-axis
    ax.set_xlabel("Weighted Score")
    ax.set_xlim(0, 5)  # force scale to always show full 0–5 range

    # remove top and right borders (spines) for a cleaner look
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    
    # automatically adjust layout to prevent overlapping elements
    plt.tight_layout()
    
    # display the plot
    plt.show()
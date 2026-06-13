# main.py - entry point for the Drug Selection Aid
# loads the dataset, collects user preferences, and displays the top recommended drugs
# to run: python main.py
# requires: pip install pandas matplotlib

import os
from datetime import datetime

from data import load_data
from filters import filter_by_condition, filter_by_form
from scoring import normalise_weights, rank_drugs
from visualisation import plot_results


def get_float_input(prompt, min_val=0.0, max_val=5.0):
    """
    Keeps asking the user for a number until they enter a valid one.
    Typing 'quit' will exit the programme.
    """
    while True:
        try:
            value = input(prompt).strip()
            if value.lower() == "quit":
                print("\nThanks for using the Drug Selection Aid. Goodbye!\n")
                exit()
            value = float(value)
            if min_val <= value <= max_val:
                return value
            else:
                print(f"  Please enter a number between {min_val:.0f} and {max_val:.0f}.")
        except ValueError:
            print("  That doesnt look like a number - please try again.")

def get_non_empty_input(prompt):
    """
    Keeps asking until the user types something.
    Typing 'quit' at any point will exit the programme.
    """
    while True:
        value = input(prompt).strip()
        if value.lower() == "quit":
            print("\nThanks for using the Drug Selection Aid. Goodbye!\n")
            exit()
        if value:
            return value
        print("  This cant be left blank - please enter a value.")


def ask_yes_no(prompt):
    """
    Asks a yes/no question and keeps asking until the user types yes or no.
    Typing 'quit' will exit the programme.
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer == "quit":
            print("\nThanks for using the Drug Selection Aid. Goodbye!\n")
            exit()
        if answer in ("yes", "y"):
            return True
        elif answer in ("no", "n"):
            return False
        else:
            print("  Please type yes or no.")


def clean_info_text(text):
    """
    Cleans up the Information text from the dataset so it shows nicely.
    The column had leftover characters that needed taking out.
    It trims to 600 characters so it doesnt flood the screen.
    """
    if not isinstance(text, str) or text.strip() == "":
        return "  No additional information available."

    # remove leftover whitespace characters from scraping
    cleaned = text.replace("\r", " ").replace("\n", " ").replace("\t", " ").strip()

    # collapse multiple spaces into one
    while "  " in cleaned:
        cleaned = cleaned.replace("  ", " ")

    if len(cleaned) > 600:
        cleaned = cleaned[:600] + "..."

    return "  " + cleaned


def save_results(ranked, condition, name, weights):
    """
    Saves the top 5 results to a text file in the project folder.
    The filename includes the condition and date so searches dont overwrite each other.
    """
    date_str = datetime.now().strftime("%Y-%m-%d")
    safe_condition = condition.replace(" ", "_").replace("/", "-")
    filename = f"{safe_condition}_results_{date_str}.txt"
    filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("=" * 60 + "\n")
        f.write("  DRUG SELECTION AID - RESULTS\n")
        f.write(f"  Patient: {name}\n")
        f.write(f"  Condition: {condition}\n")
        f.write(f"  Date: {datetime.now().strftime('%d %B %Y %H:%M')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"  Effectiveness: {weights['eff']:.2f}  |  "
                f"Ease of Use: {weights['ease']:.2f}  |  "
                f"Satisfaction: {weights['sat']:.2f}\n\n")

        for rank, (_, row) in enumerate(ranked.head(5).iterrows(), start=1):
            f.write(f"Rank {rank}: {row['Drug']}\n")
            f.write(f"  Overall Score : {row['Score']:.3f}\n")
            f.write(f"  Effectiveness : {row['Effective']} / 5\n")
            f.write(f"  Ease of Use   : {row['EaseOfUse']} / 5\n")
            f.write(f"  Satisfaction  : {row['Satisfaction']} / 5\n")
            f.write(f"  Reviews       : {int(row['ReviewCount'])}\n")
            indication = row["Indication"] if isinstance(row["Indication"], str) and row["Indication"].strip() != "" else "Not provided"
            f.write(f"  Indication    : {indication}\n")
            f.write(f"  Information   :\n{clean_info_text(row['Information'])}\n\n")

        f.write("=" * 60 + "\n")
        f.write("IMPORTANT: Always consult a doctor before taking any medication.\n")
        f.write("=" * 60 + "\n")

    return filepath


def run_search(df, name):
    """
    Runs one full search - collects the users preferences, ranks the drugs,
    and displays the results. Called in a loop so the user can search again.
    """
    # show available conditions so the user knows what to type
    available_conditions = sorted(df["Condition"].dropna().unique())
    print("\nAvailable conditions:")
    for condition in available_conditions:
        print(f"  - {condition}")

    print()

    # keep asking until a valid condition is entered
    while True:
        condition = get_non_empty_input(f"What condition are you enquiring about, {name}? ")
        filtered = filter_by_condition(df, condition)
        if not filtered.empty:
            break
        print(f"\n  No drugs found for '{condition}' - please check the spelling.\n")

    # show available drug types and let the user pick one (optional)
    available_types = sorted(filtered["Type"].dropna().unique())
    print(f"\nAvailable drug types for '{condition}': {', '.join(available_types)}")

    # offer to explain what the drug types mean before the user chooses
    if ask_yes_no("Would you like to know the difference between the drug types? (yes/no): "):
        print("""
  RX      - Prescription only. You need a doctor to prescribe this for you.
            These tend to be stronger or have a higher risk of side effects.

  OTC     - Over the counter. You can buy these without a prescription
            from a pharmacy or supermarket.

  RX/OTC  - Available both ways. Some doses or forms require a prescription
            while others can be bought over the counter.
        """)

    form = input("Preferred drug type (press Enter to skip, or type 'quit' to exit): ").strip()
    if form.lower() == "quit":
        print("\nThanks for using the Drug Selection Aid. Goodbye!\n")
        exit()

    filtered = filter_by_form(filtered, form)

    if filtered.empty:
        if form:
            print(f"\n  No '{form}' drugs found for '{condition}'.")
            print(f"  Try again without a type preference or choose from: {', '.join(available_types)}")
        else:
            print(f"\n  No drugs found for '{condition}'.")
        return

    print(f"\n{len(filtered)} drug(s) found. Now rate your priorities:\n")

    print("Rate each factor from 0 (not important) to 5 (very important).")
    print("The dataset also scores drugs out of 5 so you can compare directly.\n")

    eff  = get_float_input("  Effectiveness  (0 to 5): ", min_val=0.0, max_val=5.0)
    ease = get_float_input("  Ease of use    (0 to 5): ", min_val=0.0, max_val=5.0)
    sat  = get_float_input("  Satisfaction   (0 to 5): ", min_val=0.0, max_val=5.0)

    try:
        weights = normalise_weights({"eff": eff, "ease": ease, "sat": sat})
    except ValueError as e:
        print(e)
        return

    ranked = rank_drugs(filtered, weights)

    print("\n" + "=" * 60)
    print("   TOP RECOMMENDED DRUGS")
    print("=" * 60)

    for rank, (_, row) in enumerate(ranked.head(5).iterrows(), start=1):
        print(f"\nRank {rank}: {row['Drug']}")
        print(f"  Overall Score : {row['Score']:.3f}")
        print(f"  Effectiveness : {row['Effective']} / 5")
        print(f"  Ease of Use   : {row['EaseOfUse']} / 5")
        print(f"  Satisfaction  : {row['Satisfaction']} / 5")
        print(f"  Reviews       : {int(row['ReviewCount'])} user review(s)")
        # if indication is missing or empty, show "Not provided" instead of leaving it blank
        indication = row["Indication"] if isinstance(row["Indication"], str) and row["Indication"].strip() != "" else "Not provided"
        print(f"  Indication    : {indication}")
        print(f"  Information   :")
        print(clean_info_text(row["Information"]))
        drug_search = row["Drug"].replace(" ", "+")
        print(f"  More info     : https://www.drugs.com/search.php?searchterm={drug_search}")

    print("\n" + "-" * 60)
    print("  NOTE: This dataset does not include a cost column.")
    print("  Some price info may appear in the Information text above.")
    print("-" * 60)

    print("\n" + "=" * 60)
    print("  IMPORTANT: This tool is for informational purposes only.")
    print("  Please consult a doctor before taking any medication.")
    print("=" * 60)

    # only show the chart if there is more than one drug to compare
    if len(ranked) > 1:
        print("\nDisplaying chart...")
        print("Please exit the chart to continue.")
        plot_results(ranked)
    else:
        print("\n  Only one drug found - no chart to display.")

    if ask_yes_no("\nWould you like to save these results to a file? (yes/no): "):
        filepath = save_results(ranked, condition, name, weights)
        print(f"  Results saved to: {filepath}")


def main():
    """
    Loads the dataset, asks for the users name, then runs the search loop.
    The loop means the user can search multiple times without restarting.
    """
    print("\n" + "=" * 60)
    print("   DRUG SELECTION AID")
    print("   Helping find the right drug for you")
    print("=" * 60)
    print("\nThis tool recommends drugs based on your condition")
    print("and how much you care about different performance factors.\n")
    print("Type 'quit' at any time to exit the programme.\n")

    # ask for the users name to personalise the session
    name = get_non_empty_input("Before we begin, what is your name? ")
    print(f"\nHello {name}, let's find the right drug for you.\n")

    try:
        df = load_data("Drug.csv")
    except (FileNotFoundError, ValueError) as e:
        print(e)
        return

    while True:
        run_search(df, name)

        if not ask_yes_no("\nWould you like to search for another condition? (yes/no): "):
            print(f"\nThank you for using the Drug Selection Aid, {name}. Goodbye!\n")
            break


if __name__ == "__main__":
    main()
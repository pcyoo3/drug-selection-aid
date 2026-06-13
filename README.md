
  DRUG SELECTION AID — README
  Author: Omolola Oloyede


OVERVIEW
--------
This tool helps you find the best drug for a given medical
condition based on what you personally care about most. You
just enter your condition, rate how important effectiveness,
ease of use, and satisfaction are to you, and the programme
scores and ranks the matching drugs, showing you the top 5.

You can type "quit" at any point during the programme to exit.

------------------------------------------------------------

PROJECT FILES
-------------
All of these files need to be in the same folder to run:

  main.py          - This is what you run to start the tool.
  data.py          - Loads the dataset and checks for errors.
  filters.py       - Filters drugs by condition and type.
  scoring.py       - Scores and ranks the drugs.
  visualisation.py - Draws the bar chart.
  Drug.csv         - The drug dataset (must be in this folder).

------------------------------------------------------------

REQUIREMENTS
------------
You need Python 3.12.9 and these two libraries installed:

  - pandas
  - matplotlib

To install them, open a terminal and run:

pip install pandas
pip install matplotlib

------------------------------------------------------------

HOW TO RUN
----------
1. Make sure all the files above including Drug.csv are in
   the same folder.

2. Open a terminal or Command Prompt.

3. Navigate to the project folder:
     cd C:\Users\YourName\Downloads\Drug_Selection_Aid

4. Run:
     python main.py

------------------------------------------------------------

HOW TO USE
----------
The programme walks you through everything step by step:

  1. Enter your name when prompted.

  2. A list of available conditions will appear — type the
     one you want and press Enter. If you spell it wrong it
     will ask again.

  3. Choose a drug type (RX, OTC, or RX/OTC) or just press
     Enter to see all types. You can also ask the programme
     to explain the difference between them.

  4. Rate how important each factor is to you from 0 to 5.
     The dataset also rates drugs out of 5 so the numbers
     are directly comparable.

  5. The top 5 drugs will be shown with scores, review
     counts, indication, and a link to find more info.

  6. A bar chart will open — close it to continue.

  7. You can save the results to a text file if you want
     to keep a record or show them to your doctor.

  8. You can search again for a different condition or
     type "no" to exit.

  At any point, type "quit" to exit the programme immediately.

------------------------------------------------------------

LIMITATIONS
-----------
- The dataset does not have a dedicated cost column. Some
  drugs have pricing info in the Information field but its
  not consistent. For accurate pricing, ask a pharmacist.

- This tool is for informational purposes only and is not
  a substitute for medical advice. Always consult a doctor
  or pharmacist before taking any medication.

------------------------------------------------------------

DATASET
-------
The dataset covers 470 drugs across 37 conditions. For each
drug it includes:

  - Effective     : Effectiveness rating (out of 5)
  - Ease Of Use   : Ease of use rating (out of 5)
  - Satisfaction  : Satisfaction rating (out of 5)
  - Reviews       : Number of user reviews
  - Type          : RX, OTC, or RX/OTC
  - Indication    : On-label or off-label use
  - Information   : Drug description and pricing where available

============================================================

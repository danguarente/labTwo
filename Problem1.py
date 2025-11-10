# Author: Dan Guarente
# File Name: Problem1.py
# Date: 05/09/24
# Desc: This program will calculate the ERA of Pedro Martinez during the 1999 Season
# Input:
# Output: ERA
def main():
    earnedRuns = 49
    inningsPitched = 213.33
    # Perform era calculation, rounding to two decimal places.
    era = (round((9*earnedRuns/inningsPitched), 2))

    print(era)
if __name__ == '__main__':
    main()


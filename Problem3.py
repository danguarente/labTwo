# Author: Dan Guarente
# File Name: Problem3.py
# Date: 05/09/24
# Desc: This program will calculate the suggested tax of the total cost of a restaurant bill
# Input: 50.75
# Output: Meal Cost,Tax, Suggested Tip, Total Bill
def main():
    mealCharge = float(input("Enter the Meal Charge: "))
    # Tax the meal charge by taking 9% of the meal charge
    tax = mealCharge * 0.09
    print('Tax:', tax)
    # Get the tip by taking 18% of the meal charge
    suggestedTip = mealCharge * 0.18
    print('Suggested Tip:', suggestedTip)
    totalBill = mealCharge + tax + suggestedTip
    print('Total Bill:', totalBill)
if __name__ == "__main__":
    main()
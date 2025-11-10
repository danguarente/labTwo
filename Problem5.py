# Author: Dan Guarente
# File Name: Problem4.py
# Date: 05/09/24
# Desc: This program finds the hypotenuse (using the Pythagorean theorem) and computes the area and perimeter of a right triangle.
# Input: Two Inputs
# Output: Perimeter, Hypotenuse, and Area of a Right Triangle
import math
def main():
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = base * height // 2
    # Formula to calculate hyp
    hypotenuse = math.sqrt((base ** 2) + (height ** 2))
    perimeter = hypotenuse+base+height
    # Print all the results of the formulas based on user input
    print(f"The hypotenuse of the triangle is: {hypotenuse}\nThe area of the triangle is {area}"
          f"\nThe perimeter of the triangle is {perimeter}")
if __name__ == "__main__":
    main()


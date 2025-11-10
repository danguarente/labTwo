# Author: Dan Guarente
# File Name: Problem4.py
# Date: 05/09/24
# Desc: This program computes and prints the perimeter and area of a rectangle based on two whole numbers input by the user.
# Input: Two Inputs
# Output: Perimeter, and Area of rectangle
def main():
    length = int(input("Enter the length of the rectangle: "))
    width = int(input("Enter the width of the rectangle: "))
    # Formula for area of the area of the rectangle
    area = length * width
    # Multiply the inputs by two, because the rectangle has two more identical sides, then add the numbers together
    perimeter = (length * 2) + (width * 2)
    print("The area of the rectangle is ", area)
    print("The perimeter of the rectangle is ", perimeter)
if __name__ == "__main__":
    main()


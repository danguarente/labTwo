# Author: Dan Guarente
# File Name: Problem2.py
# Date: 05/09/24
# Desc: This program will calculate the average of five inputs
# Input: Five numbers
# Output: Output of those numbers
def main():
    # List to hold the labels for our loop
    values = ["first", "second", "third", "fourth", "fifth"]
    # Initialize sum
    sum = 0
    for val in values:
        sum += int(input(f"Enter the {val} value: "))
    print(f"Sum: {sum}\nAverage: {sum / 5.0}")
if __name__ == "__main__":
    main()
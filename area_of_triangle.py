#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Calculates area of a triangle.

import math


# Define a function to calculate the area of a triangle
def area_of_triangle(a, b, c):
    S = (a + b + c) / 2
    Area = math.sqrt(S * (S - a) * (S - b) * (S - c))
    return Area


# Greetings to the user.
def greeting():
    print("Hi Mr.user.")
    print("This code calculates the area of a triangle")
    print("The unit is in m².")


def main():

    # Function call
    greeting()
    unit = "m"

    # Ask the user if he want to use a different unit of measurement
    choice_1 = input("Do you want to use another unit for all your sides (yes/no): ")
    if choice_1 == "yes":
        choice_2 = input("cm, mm, km")
        if choice_2 == "cm":
            unit = "cm"
        elif choice_2 == "mm":
            unit = "mm"
        elif choice_2 == "km":
            unit = "km"
        else:
            print("{} is not a unit".format(choice_2))
    elif choice_1 == "no":
        unit = "m"
    else:
        print("Invalid response. The unit will be m")

    # Get all the sides
    a_str = input("Enter the value of the first side ({}): ".format(unit))
    b_str = input("Enter the value of the second side ({}): ".format(unit))
    c_str = input("Enter the value of the third side ({}): ".format(unit))

    # Convert to float
    try:
        a_float = float(a_str)
        b_float = float(b_str)
        c_float = float(c_str)

        # Side should not be negative
        if a_float <= 0 or b_float <= 0 or c_float <= 0:
            print("One or all your sides are less than zero. Please, enter new ones.")

        # Check if the sides form a triangle
        elif (
            (a_float + b_float <= c_float)
            or (a_float + c_float <= b_float)
            or (b_float + c_float <= a_float)
        ):
            print("The sides you entered do not form a triangle.")

        # Call function and display the result to the user
        else:
            area = area_of_triangle(a_float, b_float, c_float)
            print("The area of your triangle is {} {}²".format(area, unit))

    # If the sides are not valid numbers
    except ValueError:
        print("One or all your values are not valid numbers. Please, enter new ones.")


if __name__ == "__main__":

    main()

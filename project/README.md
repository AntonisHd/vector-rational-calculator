# Vector Operations with Exact Rational Arithmetic
#### Video Demo: <https://youtu.be/cBl791_ylDs?si=9bSr4VrnNZFdhBxQ>
**Name:** Antonis Hadjiandonis
**GitHub Username:** AntonisHd
**edX Username:** Antonis_Hadjiantonis,Full Name:ANTONIS HADJIANDONIS
**City/Country:** Athens,Greece,Home country:Cyprus
**Date:** 23/9/2026
#### Description:
This project is a Python program that performs addition of 2D vectors using exact fractions instead of floating-point numbers.

The main idea behind the project is to avoid the small rounding errors that can happen when using float values. For example, operations such as 0.1 + 0.2 do not always give exactly 0.3 in Python. To avoid this, I created a Rational class that stores numbers as fractions and keeps the results exact.

The program also includes a Vector2D class for working with 2D vectors. After calculating the result, the vectors can be displayed both as a table in the terminal and as a graph using matplotlib.

Features

Rational numbers

The Rational class is used to store fractions in the form of a numerator and denominator.

Positive and negative fractions are supported.
Fractions are automatically simplified using math.gcd.
A denominator of zero raises a ValueError.
Addition works between two Rational objects and between a Rational and an integer.
Fractions can also be converted to float when they need to be used by matplotlib.

2D vectors

The Vector2D class stores the x and y coordinates as Rational objects.

The + operator is overloaded so that two vectors can be added directly while keeping the result exact.

User input

The pvt function is used to read vectors from the user.

It accepts inputs such as:

(1/2, 3/4)
1/2, 3/4
3, -4

The function removes unnecessary spaces and parentheses and checks that the input has the correct format.

Table output

The ft function creates a formatted table using tabulate.

The table shows the input vectors, their assigned colors, and the resulting vector.

Vector graph

The plot_vectors function uses matplotlib to draw the vectors on a Cartesian coordinate system.

Vector 1 is shown in blue, Vector 2 in green, and their sum in red. The graph also adjusts the axis limits depending on the size of the vectors and keeps the origin (0,0) visible.

Project Files
project.py
Contains the main program. It includes the Rational and Vector2D classes, as well as the pvt, calc, ft, plot_vectors, and main functions.
test_project.py
Contains the pytest tests for the program. The tests check fraction simplification, addition, invalid inputs, zero denominators, vector addition, and table output.
requirements.txt
Contains the external libraries needed by the project: matplotlib, tabulate, and pytest.
Design Decisions

One of the main decisions in this project was to use fractions instead of float values for the calculations.

Using floating-point numbers can cause small precision problems, especially with fractions such as 1/3 or 1/7. Since the purpose of the project is to get exact results, I decided to create my own Rational class instead.

matplotlib, however, works with normal Python floating-point values when drawing the vectors. For this reason, the Rational class includes a to_float() method. This conversion is only used when plotting the vectors, while the actual calculations are kept as exact fractions.

"""
Assignment 5 - Question 20
Write a program to store the first 100 natural numbers in a text file.
"""

import os

# Create a sample input file if it does not already exist
if not os.path.exists("sample.txt"):
    with open("sample.txt", "w") as _f:
        _f.write("Python is a popular programming language.\n"
                 "It is easy to learn and powerful.\n"
                 "Python supports files, modules & packages!\n"
                 "Hello World 123\n"
                 "the end of the file\n")

with open("numbers.txt", "w") as f:
    for i in range(1, 101):
        f.write(str(i) + "\n")
print("First 100 natural numbers saved to numbers.txt")

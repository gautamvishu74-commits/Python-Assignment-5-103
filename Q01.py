"""
Assignment 5 - Question 1
Write a Python program to open an existing text file in read mode and display its contents.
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

with open("sample.txt", "r") as f:
    print(f.read())

"""
Assignment 5 - Question 11
Write a program to create a new text file and write a welcome message into it.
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

with open("welcome.txt", "w") as f:
    f.write("Welcome to Python File Handling!\n")
print("File 'welcome.txt' created.")

"""
Assignment 5 - Question 37
Write a program to read a file and display only those lines that start with a particular character.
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

ch = input("Enter starting character: ")
with open("sample.txt") as f:
    for line in f:
        if line.startswith(ch):
            print(line.rstrip())

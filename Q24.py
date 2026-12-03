"""
Assignment 5 - Question 24
Write a program to demonstrate opening a file in read and write mode (r+).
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

with open("sample.txt", "r+") as f:
    print("Reading:", f.readline().rstrip())
    f.seek(0, 2)               # move to end
    f.write("Added using r+ mode\n")
    f.seek(0)
    print("After write:\n" + f.read())

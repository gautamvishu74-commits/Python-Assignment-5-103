"""
Assignment 5 - Question 28
Write a program to change the file pointer position using seek().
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

with open("sample.txt") as f:
    f.seek(7)
    print("From position 7:", f.read(10))
    f.seek(0)
    print("After seek(0)  :", f.read(6))

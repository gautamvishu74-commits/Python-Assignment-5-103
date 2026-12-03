"""
Assignment 5 - Question 27
Write a program to display the current file pointer position using tell().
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
    print("Initial position:", f.tell())
    f.read(15)
    print("After reading 15 chars:", f.tell())
    f.readline()
    print("After reading rest of line:", f.tell())

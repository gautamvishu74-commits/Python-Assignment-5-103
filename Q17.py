"""
Assignment 5 - Question 17
Write a program to copy the contents of one text file into another file.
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

with open("sample.txt") as src, open("copy.txt", "w") as dst:
    dst.write(src.read())
print("Contents copied to copy.txt")
print(open("copy.txt").read())

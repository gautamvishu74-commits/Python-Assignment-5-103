"""
Assignment 5 - Question 13
Write a program to write multiple lines into a file using the writelines() function.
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

lines = ["First line\n", "Second line\n", "Third line\n"]
with open("lines.txt", "w") as f:
    f.writelines(lines)
print("Lines written using writelines().")

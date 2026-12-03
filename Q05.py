"""
Assignment 5 - Question 5
Write a program to read all lines of a file using the readlines() function.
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
    lines = f.readlines()
print(lines)
for line in lines:
    print(line.rstrip())

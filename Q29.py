"""
Assignment 5 - Question 29
Write a program to read a file from a specified file pointer position.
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

pos = int(input("Enter file pointer position: "))
with open("sample.txt") as f:
    f.seek(pos)
    print("Content from position", pos, ":")
    print(f.read())

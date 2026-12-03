"""
Assignment 5 - Question 26
Write a program to demonstrate opening a file in append and read mode (a+).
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

with open("aplus_demo.txt", "a+") as f:
    f.write("Line added in a+ mode\n")
    f.seek(0)
    print(f.read())

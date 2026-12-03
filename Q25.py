"""
Assignment 5 - Question 25
Write a program to demonstrate opening a file in write and read mode (w+).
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

with open("wplus_demo.txt", "w+") as f:
    f.write("Hello w+ mode\nSecond line\n")
    f.seek(0)
    print(f.read())

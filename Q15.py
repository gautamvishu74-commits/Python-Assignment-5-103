"""
Assignment 5 - Question 15
Write a program to append additional text to an existing file.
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

with open("append_demo.txt", "w") as f:
    f.write("Original line\n")
with open("append_demo.txt", "a") as f:
    f.write("Appended line\n")
with open("append_demo.txt") as f:
    print(f.read())

"""
Assignment 5 - Question 30
Write a program to demonstrate the use of close() and check whether a file is closed.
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

f = open("sample.txt")
print("Closed before close()?", f.closed)
f.close()
print("Closed after close()? ", f.closed)

"""
Assignment 5 - Question 22
Write a program to demonstrate opening a file in write mode (w).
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

f = open("w_demo.txt", "w")
print("Mode:", f.mode)
f.write("Created/overwritten using 'w' mode\n")
f.close()
print(open("w_demo.txt").read())

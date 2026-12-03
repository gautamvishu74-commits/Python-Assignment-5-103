"""
Assignment 5 - Question 23
Write a program to demonstrate opening a file in append mode (a).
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

f = open("a_demo.txt", "a")
print("Mode:", f.mode)
f.write("Line added in 'a' mode\n")
f.close()
print(open("a_demo.txt").read())

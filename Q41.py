"""
Assignment 5 - Question 41
Write a program to check whether a specified file exists using standard file-related functions.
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

name = input("Enter file name to check: ")
if os.path.exists(name):
    print(name, "exists")
    print("Is a file:", os.path.isfile(name))
else:
    print(name, "does not exist")

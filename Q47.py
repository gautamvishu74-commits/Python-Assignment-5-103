"""
Assignment 5 - Question 47
Write a program to check whether a specified path represents a file or directory.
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

path = input("Enter a path: ")
if os.path.isfile(path):
    print(path, "is a file")
elif os.path.isdir(path):
    print(path, "is a directory")
else:
    print(path, "does not exist")

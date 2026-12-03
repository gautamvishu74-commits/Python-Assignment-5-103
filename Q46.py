"""
Assignment 5 - Question 46
Write a program to display all filenames present in a specified directory.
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

path = input("Enter directory path (press Enter for current): ") or "."
if os.path.isdir(path):
    for name in os.listdir(path):
        print(name)
else:
    print("Not a valid directory")

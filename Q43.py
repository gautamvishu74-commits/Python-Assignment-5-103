"""
Assignment 5 - Question 43
Write a program to rename an existing file using the os module.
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

with open("old_name.txt", "w") as f:
    f.write("This file will be renamed.\n")
os.rename("old_name.txt", "new_name.txt")
print("Renamed old_name.txt -> new_name.txt")
print("new_name.txt exists:", os.path.exists("new_name.txt"))

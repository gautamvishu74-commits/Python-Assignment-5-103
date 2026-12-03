"""
Assignment 5 - Question 49
Write a program to rename a text file and then display its contents.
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

with open("before.txt", "w") as f:
    f.write("Content of the file to be renamed.\nSecond line.\n")
os.rename("before.txt", "after.txt")
print("Renamed before.txt -> after.txt. Contents:")
with open("after.txt") as f:
    print(f.read())

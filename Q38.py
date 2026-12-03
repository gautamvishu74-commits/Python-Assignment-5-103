"""
Assignment 5 - Question 38
Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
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

with open("sample.txt") as src, open("upper.txt", "w") as dst:
    dst.write(src.read().upper())
print("Uppercase content written to upper.txt:")
print(open("upper.txt").read())

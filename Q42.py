"""
Assignment 5 - Question 42
Write a program to display the name and other available information of a file using appropriate file-related functions.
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
print("Name     :", f.name)
print("Mode     :", f.mode)
print("Closed   :", f.closed)
print("Encoding :", f.encoding)
f.close()
print("Size     :", os.path.getsize("sample.txt"), "bytes")
print("Absolute path:", os.path.abspath("sample.txt"))

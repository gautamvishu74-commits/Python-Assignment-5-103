"""
Assignment 5 - Question 2
Write a program to read the entire contents of a file using the read() function.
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
content = f.read()
f.close()
print(content)

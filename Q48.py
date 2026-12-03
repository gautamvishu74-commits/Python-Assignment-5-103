"""
Assignment 5 - Question 48
Write a program to demonstrate the use of os.path.exists() and os.path.getsize().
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

print("sample.txt exists:", os.path.exists("sample.txt"))
print("nofile.txt exists:", os.path.exists("nofile.txt"))
print("Size of sample.txt:", os.path.getsize("sample.txt"), "bytes")

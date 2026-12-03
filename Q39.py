"""
Assignment 5 - Question 39
Write a program to read a file and write its contents into another file in reverse character order.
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

with open("sample.txt") as src:
    data = src.read()
with open("reversed.txt", "w") as dst:
    dst.write(data[::-1])
print("Reversed content written to reversed.txt:")
print(open("reversed.txt").read())

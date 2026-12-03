"""
Assignment 5 - Question 12
Write a program to write five student names into a text file.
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

names = ["Amit", "Riya", "Karan", "Sneha", "Rahul"]
with open("students.txt", "w") as f:
    for n in names:
        f.write(n + "\n")
print("Student names written to students.txt")

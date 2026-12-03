"""
Assignment 5 - Question 31
Write a program to count the number of vowels in a text file.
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

with open("sample.txt") as f:
    data = f.read().lower()
print("Vowels =", sum(1 for ch in data if ch in "aeiou"))

"""
Assignment 5 - Question 34
Write a program to count the occurrences of a particular word in a text file.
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

word = input("Enter the word to count: ")
with open("sample.txt") as f:
    words = f.read().lower().split()
cleaned = [w.strip(".,!?;:&") for w in words]
print(f"'{word}' occurs {cleaned.count(word.lower())} time(s)")

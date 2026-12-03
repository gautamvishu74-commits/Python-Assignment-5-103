"""
Assignment 5 - Question 35
Write a program to search for a specific word in a file and display whether it exists.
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

word = input("Enter word to search: ")
with open("sample.txt") as f:
    data = f.read()
print("Word exists" if word.lower() in data.lower() else "Word does not exist")

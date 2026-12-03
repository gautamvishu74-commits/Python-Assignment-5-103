"""
Assignment 5 - Question 9
Write a program to display only those lines of a file that contain a particular word.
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

word = input("Enter the word to search: ")
found = False
with open("sample.txt") as f:
    for line in f:
        if word.lower() in line.lower():
            print(line.rstrip())
            found = True
if not found:
    print("No line contains", word)

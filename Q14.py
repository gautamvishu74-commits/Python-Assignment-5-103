"""
Assignment 5 - Question 14
Write a program to accept text from the user and store it in a file.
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

text = input("Enter text to store in file: ")
with open("user_text.txt", "w") as f:
    f.write(text)
print("Text saved to user_text.txt")

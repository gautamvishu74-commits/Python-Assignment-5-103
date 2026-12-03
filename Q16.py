"""
Assignment 5 - Question 16
Write a program to demonstrate the difference between write mode and append mode.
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

with open("mode_demo.txt", "w") as f:
    f.write("First content\n")
with open("mode_demo.txt", "w") as f:   # overwrites
    f.write("Written with 'w' (old content erased)\n")
print("After write mode:")
print(open("mode_demo.txt").read())
with open("mode_demo.txt", "a") as f:   # adds to end
    f.write("Added with 'a' (old content kept)\n")
print("After append mode:")
print(open("mode_demo.txt").read())

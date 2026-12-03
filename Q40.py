"""
Assignment 5 - Question 40
Write a program to merge the contents of two text files into a third file.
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

with open("file1.txt", "w") as f:
    f.write("Contents of file 1\n")
with open("file2.txt", "w") as f:
    f.write("Contents of file 2\n")
with open("merged.txt", "w") as out:
    for name in ("file1.txt", "file2.txt"):
        with open(name) as f:
            out.write(f.read())
print("Merged file contents:")
print(open("merged.txt").read())

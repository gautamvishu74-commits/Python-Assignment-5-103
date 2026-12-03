"""
Assignment 5 - Question 50
Write a program to create a text file, write data into it, read its contents, close it and finally delete it.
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

name = "temp_demo.txt"
with open(name, "w") as f:
    f.write("Temporary data\nLine two\n")
print("File created and data written.")
with open(name, "r") as f:
    print("Contents read:")
    print(f.read())
print("File closed:", f.closed)
os.remove(name)
print("File deleted. Exists?", os.path.exists(name))

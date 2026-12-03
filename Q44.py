"""
Assignment 5 - Question 44
Write a program to delete an existing file using the os module.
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

with open("delete_me.txt", "w") as f:
    f.write("Temporary file\n")
print("Exists before delete:", os.path.exists("delete_me.txt"))
os.remove("delete_me.txt")
print("Exists after delete :", os.path.exists("delete_me.txt"))

"""
Assignment 5 - Question 45
Write a program to create a new directory using the os module.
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

d = "my_new_folder"
if not os.path.exists(d):
    os.mkdir(d)
    print("Directory created:", d)
else:
    print("Directory already exists:", d)

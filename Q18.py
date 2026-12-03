"""
Assignment 5 - Question 18
Write a program to write student details such as name, roll number and marks into a file.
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

name = input("Enter name: ")
roll = input("Enter roll number: ")
marks = input("Enter marks: ")
with open("student_details.txt", "a") as f:
    f.write(f"Name: {name}, Roll No: {roll}, Marks: {marks}\n")
print("Details saved to student_details.txt")

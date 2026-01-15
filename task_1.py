# Task 1: Read a File and Handle Errors 
# Problem Statement:  Write a Python program that:
# 1.   Opens and reads a text file named sample.txt.
# 2.   Prints its content line by line.
# 3.   Handles errors gracefully if the file does not exist.


# open file
try:
    file_obj = open("sample.txt","r")
    line_1=file_obj.readline()
    line_2=file_obj.readline()
    line_3=file_obj.readline()
    file_obj.close()
    print("Reading File Content.")
    print(f"Line 1: {line_1}")
    print(f"Line 2: {line_2}")
    print(f"Line 3: {line_3}")
except FileNotFoundError as e:
    print(e)   



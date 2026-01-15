# Problem Statement: Write a Python program that:
# 1.   Takes user input and writes it to a file named output.txt.
# 2.   Appends additional data to the same file.
# 3.   Reads and displays the final content of the file.

# Expected Output:
# Enter text to write to the file: Hello, Python!
# Data successfully written to output.txt.
# Enter additional text to append: Learning file handling in Python.
# Data successfully appended.
# Final content of output.txt:
# Hello, Python!
# Learning file handling in Python.


file_write_obj = open("output.txt","w")

input_text1=input("Enter text to write to the file: ")

file_write_obj.write(input_text1 +"\n")
file_write_obj.close()

print("Data successfully written to output.txt")


input_text2=input("Enter additional text to append: ")
file_append_obj= open("output.txt","a")

file_append_obj.write(input_text2 + "\n")
file_append_obj.close()

print("Final content of output.txt")
file_data_obj = open("output.txt","r")
file_data = file_data_obj.read()
file_data_obj.close()

print(file_data)


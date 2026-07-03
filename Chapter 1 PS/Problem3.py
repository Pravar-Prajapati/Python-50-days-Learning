import os

# Specify the directory you want to list
directory_path = input("Enter the directory path: ")

# Check if the directory exists
if os.path.isdir(directory_path):
    print(f"Contents of '{directory_path}':")
    contents = os.listdir(directory_path)
    for item in contents:
        print(item)
else:
    print("The specified path is not a valid directory.")

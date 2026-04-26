
import os

# create directory
os.makedirs("test_folder/subfolder", exist_ok=True)

print("Directories created.")

# list files and folders
print("Directory contents:")
print(os.listdir("."))

# current working directory
print("Current directory:")
print(os.getcwd())
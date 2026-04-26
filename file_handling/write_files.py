
with open("sample.txt", "w") as file:
    file.write("Hello\n")
    file.write("Python File Handling\n")
    file.write("Practice 6\n")

print("File created and data written.")

# append example
with open("sample.txt", "a") as file:
    file.write("New line added.\n")

print("Data appended.")
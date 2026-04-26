
with open("sample.txt", "r") as file:
    content = file.read()
    print("Full file content:")
    print(content)

with open("sample.txt", "r") as file:
    print("Line by line:")
    for line in file.readlines():
        print(line.strip())
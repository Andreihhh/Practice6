
import shutil
import os

os.makedirs("destination", exist_ok=True)

# move file
if os.path.exists("sample.txt"):
    shutil.move("sample.txt", "destination/sample.txt")
    print("File moved.")
else:
    print("File not found.")
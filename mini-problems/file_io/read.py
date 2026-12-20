file = open("data.txt", "r")

print(file.read())
print(file.read())

file.close()

import os
import subprocess
import sys

base_dir = "/Users/MinaliKancharla/Desktop/CS/python-practice"
script_dir = os.path.join(base_dir, "mini-problems")
data_file = os.path.join(base_dir, "data.txt")
script_file = os.path.join(script_dir, "read.py")

os.makedirs(script_dir, exist_ok=True)

# 1. Create and write data.txt using standard file I/O
with open(data_file, "w", encoding="utf-8") as f:
    f.write("Hello from data.txt!\n")

# 2. Create read.py using standard file I/O
script_code = """import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "..", "data.txt")

with open(data_path, "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
"""

with open(script_file, "w", encoding="utf-8") as f:
    f.write(script_code)

# 3. Run read.py
result = subprocess.run([sys.executable, script_file], capture_output=True, text=True)
print(result.stdout)
if result.stderr:
    print(result.stderr)
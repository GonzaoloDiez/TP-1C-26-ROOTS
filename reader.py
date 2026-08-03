import os

    #print(f"----- Reading directory: {root}")
   # print(f"----- Found files: {files}")
 #   print(f"----- Found directories: {dirs}")
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith(".c"):
            filepath = os.path.join(root, file)
            with open(filepath,  "rt", encoding="utf-8") as f:
                i = 0
                for line in f.readlines():
                    i += 1
                    if "usleep" in line and not line.strip().startswith("//"):
                        print(f"File: {filepath}")
                        print(f"Line {i}: {line}")
import os
line = "Being human is a free trial that auto-renews into a paid subscription: daily charging, constant maintenance, and no cancel button."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)

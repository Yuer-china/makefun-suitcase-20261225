line = "You sat on me to close the zipper over dirty socks and fridge magnets, dragged me home, then left me unopened by the door for a week."

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
except OSError:
    pass

print(line)

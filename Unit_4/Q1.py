from datetime import datetime
from collections import Counter

levels = ["INFO", "WARNING", "ERROR"]

# Create sample log file
with open("server.log", "w") as f:
    for i in range(20):
        level = levels[i % 3]
        f.write(f"2026-12-18 10:{i:02d}:00 {level} Server message {i}\n")

# Read and analyze file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.split()

print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", len(data))

for level in levels:
    print(level, ":", data.count(level))

# Find top 5 words
counter = Counter(words)
print("Top 5 Words:", counter.most_common(5))

# Write report
with open("report.txt", "w") as f:
    f.write("SERVER LOG REPORT\n")
    f.write("Total Lines: " + str(len(lines)) + "\n")
    f.write("Total Words: " + str(len(words)) + "\n")
    f.write("Total Characters: " + str(len(data)) + "\n")

    for level in levels:
        f.write(level + ": " + str(data.count(level)) + "\n")

    f.write("Top Words: " + str(counter.most_common(5)))

# Append timestamp
with open("audit.txt", "a") as f:
    f.write("Executed: " + str(datetime.now()) + "\n")

print("Report generated successfully!")

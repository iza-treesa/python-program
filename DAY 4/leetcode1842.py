productIds = ["101", "102", "103", "104", "102", "105", "106", "103"]

count = {}

# Count occurrences
for pid in productIds:
    if pid in count:
        count[pid] += 1

# Find IDs that appear only once
result = set()

for pid in count:
    if count[pid] == 1:
        result.add(pid)

print(result)

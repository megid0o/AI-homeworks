import csv
import json

# #1
tasks = []
with open("data/todo.txt", "r", encoding="utf-8") as f:
    for line in f:
        if line.strip():
            tasks.append(line.strip())

new_task = input()
tasks.append(new_task)

with open("data/todo.txt", "w", encoding="utf-8") as f:
    for task in tasks:
        f.write(task + "\n")

print(len(tasks))

# #2
counts = {}
total = 0

with open("data/visits.txt", "r", encoding="utf-8") as f:
    for line in f:
        site = line.strip()
        if not site:
            continue
        counts[site] = counts.get(site, 0) + 1
        total += 1

top_site = ""
max_visits = -1

with open("data/report.txt", "w", encoding="utf-8") as f:
    for site, count in counts.items():
        percent = round(count / total * 100, 1)
        res = f"{site}: {count} ({percent}%)\n"
        print(res.strip())
        f.write(res)
        if count > max_visits:
            max_visits = count
            top_site = site
    f.write(f"TOP SITE: {top_site}\n")

# #3
good_students = []
total_count = 0

with open("data/students.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total_count += 1
        row["age"] = int(row["age"])
        row["grade"] = int(row["grade"])
        if row["grade"] >= 85:
            good_students.append(row)

fieldnames = ["name", "age", "grade"]
with open("data/good_students.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(good_students)

print(total_count)
print(len(good_students))
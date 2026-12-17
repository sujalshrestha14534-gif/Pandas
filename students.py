
import json

with open("students.json", "r") as file:
    data = json.load(file)

print(data)

for student in data["students"]:
    print(student["name"], student["marks"])


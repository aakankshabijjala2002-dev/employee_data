import csv
import os

file_name = "examples/employees.csv"
base_folder = "examples/departments"

#task1
departments = set()

with open(file_name,"r")as file:
    reader = csv.DictReader(file)
    for row in reader:
        team = row["Team"]
        gender = row["Gender"]

        if team == "":
            team = "Unknown"

        departments.add(team)

        folder = os.path.join(base_folder, team, gender)
        os.makedirs(folder, exist_ok=True)

        csv_path = os.path.join(folder, f"{team}_{gender}.csv")

        file_exists = os.path.exists(csv_path)

        with open(csv_path, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=row.keys())

            if not file_exists:
                writer.writeheader()

            writer.writerow(row)

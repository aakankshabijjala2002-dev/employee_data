import csv
import os

file_name = "examples/employees.csv"
report_file = "department_salary_report.csv"


dept_data = {}

with open(file_name, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        team = row["Team"].strip() or "Unknown"
        salary = float(row["Salary"])
        name = row["First Name"]

        if team not in dept_data:
            dept_data[team] = {
                "total": 0,
                "count": 0,
                "max_salary": 0,
                "max_name": ""
            }

        dept_data[team]["total"] += salary
        dept_data[team]["count"] += 1

        if salary > dept_data[team]["max_salary"]:
            dept_data[team]["max_salary"] = salary
            dept_data[team]["max_name"] = name


with open("examples/department_salary_report.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["Department", "Average Salary", "Highest Earner", "Highest Salary"])

    for dept, values in dept_data.items():
        avg = values["total"] / values["count"]

        writer.writerow([
            dept,
            round(avg, 2),
            values["max_name"],
            values["max_salary"]
        ])

for dept in dept_data:

    total_salary = dept_data[dept]["total"]

    for gender in ["Male", "Female"]:

        file_path = f"examples/departments/{dept}/{gender}/{dept}_{gender}.csv"

        if os.path.exists(file_path):

            with open(file_path, "r") as f:
                reader = csv.DictReader(f)
                data = list(reader)
                fieldnames = reader.fieldnames + ["pct_dpt_salary"]

                fieldnames = list(dict.fromkeys(reader.fieldnames))

                if "pct_dpt_salary" not in fieldnames:
                    fieldnames.append("pct_dpt_salary")

            with open(file_path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()

                for row in data:
                    salary = float(row["Salary"])
                    row["pct_dpt_salary"] = round((salary / total_salary) * 100, 2)
                    writer.writerow(row)

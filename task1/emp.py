import pandas as pd
import os

df = pd.read_csv(r"C:\Python_D\task1\employees.csv")
#task1
df["Team"] = df["Team"].fillna("Unknown")
department = df["Team"].unique()

for dept in department:
    dept_path = os.path.join("department",dept)
    os.makedirs(dept_path, exist_ok=True)

#task2

for dept,dept_df in df.groupby("Team"):
    dept_path = os.path.join("department",dept)
    
    for gender,gender_df in dept_df.groupby("Gender"):
        gender_path = os.path.join(dept_path,gender)
        os.makedirs(gender_path, exist_ok=True)

        file_name = f"{dept}_{gender}.csv"
        file_path = os.path.join(gender_path,file_name)

        gender_df.to_csv(file_path, index = False)

#task3

salaries = df.groupby("Team").agg(average_salary =("Salary", "mean"),highest_salary = ("Salary","max")).reset_index()

highest_earn = df.loc[df.groupby("Team")["Salary"].idxmax(),["Team","First Name"]]

report = salaries.merge(highest_earn, on="Team")
report.rename(columns={"First Name": "highest_earn"}, inplace=True)
report.to_csv("department_salary_report.csv",index=False)

#task4

df["dept_total_salary"] = df.groupby("Team")["Salary"].transform("sum")

df["pct_dpt_salary"] = (df["Salary"]/df["dept_total_salary"])*100

print(df)
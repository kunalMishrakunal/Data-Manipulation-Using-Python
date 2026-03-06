import pandas as pd

#DataFrame 1
df1 = pd.DataFrame({
    "EmployeeID" : [1, 2, 3],
    "Name" : ["Rahul", "Aman", "Priya"]
})

#DataFrame 2
df2 = pd.DataFrame({
    "EmployeeID" : [1, 2, 3],
    "Salary" : [50000, 60000, 70000]
})

#merge

result = pd.merge(df1, df2, on="EmployeeID")

print(result)


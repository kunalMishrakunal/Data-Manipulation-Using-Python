import pandas as pd

df1 = pd.DataFrame({
    "RollNo" : [10, 11, 12],
    "Name" : ["Radha", "Shayam", "Gopal"]
})

df2 = pd.DataFrame({
    "RollNo" : [10, 11, 12],
    "Marks" : [99, 98, 98]
})

result = pd.merge(df1, df2, on="RollNo")
print(result)
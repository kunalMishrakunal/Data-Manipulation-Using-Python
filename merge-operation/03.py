import pandas as pd



df1 = pd.DataFrame({
    "City" : ["Allahabad", "Lucknow", "Kanpur"],
    "State" : ["UP", "MP", "JK"]
})


df2 = pd.DataFrame({
    "State" : ["UP", "MP", "JK"],
    "Population" : [10000, 20000, 30000]
})

result = pd.merge(df1, df2, on = "State")

print(result)
import pandas as pd

#inner join is the default join type in pandas merge function. It returns only the rows that have matching values in both dataframes.
#innner join keeps only matching rows.

student = pd.DataFrame({
    "StudentID" : [101, 102, 103],
    "Name" : ["Amit", "Neha", "Riya"]
})

grades = pd.DataFrame({
    "StudentID" : [101, 102],
    "Grade" : ["A", "B"]
})

result = pd.merge(student, grades, on="StudentID", how="inner")
print(result)
import pandas as pd

df1 = pd.DataFrame({
    "OrderID" : [1, 2, 3],
    "ProductID" : [101, 102, 103]
})

df2 = pd.DataFrame({
    "ProductID" : [101, 102, 104],
    "Price" : [200, 300, 400]
})

result = pd.merge(df1, df2, on = "ProductID")
print(result)